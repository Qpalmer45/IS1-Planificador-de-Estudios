"use strict";
/* Juegos mentales. API REST Flask para Sudoku, Web Crypto y localStorage para 2048/Simon. */
(() => {
  const $ = id => document.getElementById(id);
  if (!$("sudoku-board")) return;
  const email = $("user-email-display")?.textContent?.trim() || "guest";
  // Persistencia en localStorage con tolerancia a navegadores que la bloquean.
  const store = (key, value) => { try { localStorage.setItem(key, JSON.stringify(value)); } catch (_) {} };
  const read = key => { try { return JSON.parse(localStorage.getItem(key) || "null"); } catch (_) { return null; } };
  // Entero aleatorio; prefiere Web Crypto y recurre a Math.random si no está disponible.
  const randomInt = n => {
    if (window.crypto?.getRandomValues) {
      const values = new Uint32Array(1); window.crypto.getRandomValues(values);
      return values[0] % n;
    }
    return Math.floor(Math.random() * n);
  };
  // Activa un brillo breve sobre el elemento al batir un récord.
  const celebrateRecord = el => {
    if (!el) return;
    el.classList.remove("record-new");
    void el.offsetWidth;
    el.classList.add("record-new");
    setTimeout(() => el.classList.remove("record-new"), 1500);
  };

  // Sudoku diario: nunca exponer la solución en el GET; comprobar en el servidor.
  let sudokuInitial = null, sudokuValues = null, sudokuKey = "";
  const sudokuBestKey = "studyplan:sudoku:best-time:v1:" + email;
  let sudokuStart = 0;
  const sudokuHighscore = $("sudoku-highscore");
  const formatSeconds = s => s >= 60 ? Math.floor(s / 60) + " min " + (s % 60) + " s" : s + " s";
  function renderSudokuRecord() {
    const best = Number(read(sudokuBestKey));
    if (sudokuHighscore) sudokuHighscore.textContent = best > 0 ? "Récord: " + formatSeconds(best) : "";
  }
  const sudokuCells = [];
  for (let i = 0; i < 81; i++) {
    const input = document.createElement("input");
    input.type = "text"; input.inputMode = "numeric"; input.maxLength = 1;
    input.setAttribute("aria-label", "Fila " + (Math.floor(i / 9) + 1) + ", columna " + (i % 9 + 1));
    input.className = "sudoku-cell";
    if (i % 9 === 2 || i % 9 === 5) input.classList.add("block-right");
    if (Math.floor(i / 9) === 2 || Math.floor(i / 9) === 5) input.classList.add("block-bottom");
    input.addEventListener("input", () => {
      if (!sudokuInitial) return;
      const value = /^[1-9]$/.test(input.value) ? Number(input.value) : 0;
      input.value = value ? String(value) : "";
      sudokuValues[Math.floor(i / 9)][i % 9] = value;
      store(sudokuKey, sudokuValues);
      $("sudoku-status").textContent = "Progreso guardado automáticamente.";
    });
    sudokuCells.push(input); $("sudoku-board").append(input);
  }
  // Repinta las casillas del Sudoku aplicando pistas fijas y valores guardados.
  function renderSudoku() {
    sudokuCells.forEach((cell, i) => {
      const r = Math.floor(i / 9), c = i % 9, fixed = sudokuInitial[r][c] !== 0;
      cell.value = sudokuValues[r][c] || "";
      cell.readOnly = fixed;
      cell.classList.toggle("fixed", fixed);
    });
  }
  // Descarga el Sudoku del día y restaura la partida guardada en localStorage.
  async function loadSudoku() {
    try {
      const response = await fetch("/api/juegos/sudoku/diario", {credentials:"same-origin"});
      if (!response.ok) throw Error("Error HTTP");
      const data = await response.json();
      if (!Array.isArray(data.tablero) || data.tablero.length !== 9 || data.tablero.some(row => !Array.isArray(row) || row.length !== 9)) throw Error("Tablero inválido");
      sudokuInitial = data.tablero;
      sudokuKey = "studyplan:sudoku:v1:" + email + ":" + data.fecha;
      const saved = read(sudokuKey);
      sudokuValues = saved && saved.length === 9 && saved.every(row => Array.isArray(row) && row.length === 9)
        ? saved.map((row,r) => row.map((n,c) => sudokuInitial[r][c] || (Number.isInteger(n) && n >= 0 && n <= 9 ? n : 0)))
        : sudokuInitial.map(row => row.slice());
      renderSudoku(); $("sudoku-status").textContent = "Sudoku del " + data.fecha + ".";
      sudokuStart = Date.now();
      renderSudokuRecord();
    } catch (_) { $("sudoku-status").textContent = "No se ha podido cargar el Sudoku. Recarga la página."; }
  }
  // Si Flask deja de responder, se puede comprobar el tablero que ya está cargado.
  function checkSudokuLocally(board, initial) {
    const validGroup = group => group.every(n => Number.isInteger(n) && n >= 1 && n <= 9)
      && new Set(group).size === 9;
    const restantes = board.flat().filter(n => n === 0).length;
    const cluesMatch = initial.every((row, r) => row.every((n, c) => n === 0 || n === board[r][c]));
    const complete = restantes === 0 && cluesMatch && board.every(validGroup)
      && board[0].every((_, c) => validGroup(board.map(row => row[c])))
      && [0, 3, 6].every(r => [0, 3, 6].every(c => validGroup(
        board.slice(r, r + 3).flatMap(row => row.slice(c, c + 3))
      )));
    return {completo: complete, restantes};
  }
  $("sudoku-check").addEventListener("click", async () => {
    if (!sudokuValues) return;
    const board = sudokuValues.map(row => row.slice());
    let suffix = "";
    try {
      let response, data;
      try {
        response = await fetch("/api/juegos/sudoku/comprobar", {
          method:"POST", credentials:"same-origin", headers:{"Content-Type":"application/json"},
          body:JSON.stringify({tablero:board})
        });
      } catch (error) {
        if (error?.name !== "TypeError") throw error;
        data = checkSudokuLocally(board, sudokuInitial);
        suffix = " (Comprobación local: sin conexión con el servidor)";
      }
      if (response) {
        data = await response.json();
        if (!response.ok) throw Error(data.error || "No se pudo comprobar");
      }
      if (data.completo) {
        const elapsed = Math.max(1, Math.round((Date.now() - sudokuStart) / 1000));
        const best = Number(read(sudokuBestKey));
        if (!best || elapsed < best) {
          store(sudokuBestKey, elapsed);
          if (sudokuHighscore) sudokuHighscore.textContent = "¡Nuevo récord: " + formatSeconds(elapsed) + "!";
          celebrateRecord(sudokuHighscore);
          $("sudoku-status").textContent = "¡Sudoku completado! Nuevo récord: " + formatSeconds(elapsed) + "." + suffix;
        } else {
          $("sudoku-status").textContent = "¡Sudoku completado! Tu récord es " + formatSeconds(best) + "." + suffix;
        }
      } else {
        $("sudoku-status").textContent = (data.restantes > 0
          ? "Todavía no es correcto. Casillas vacías: " + data.restantes + "."
          : "El tablero está lleno, pero no es correcto. Revisa las filas, columnas y bloques.") + suffix;
      }
    } catch (error) { $("sudoku-status").textContent = error.message; }
  });
  $("sudoku-reset").addEventListener("click", () => {
    if (!sudokuInitial) return;
    sudokuValues = sudokuInitial.map(row => row.slice()); store(sudokuKey, sudokuValues);
    sudokuStart = Date.now();
    renderSudoku(); $("sudoku-status").textContent = "Sudoku reiniciado.";
  });
  void loadSudoku();

  // 2048: reglas deterministas en cliente, números aleatorios mediante Web Crypto.
  const key2048 = "studyplan:2048:v1:" + email;
  const record2048Key = "studyplan:2048:record:v1:" + email;
  const highscore2048 = $("game2048-highscore");
  // Puntuación del récord recién batido en esta sesión, para mantener el texto de celebración.
  let justBeat2048 = 0;
  let game = read(key2048);
  if (!game || !Array.isArray(game.board) || game.board.length !== 16 || !game.board.every(n => Number.isInteger(n) && n >= 0)) game = {board:Array(16).fill(0),score:0};
  // Coloca una ficha nueva (2 o 4) en una casilla vacía al azar.
  function spawn() {
    const empty = game.board.map((n,i) => n ? -1 : i).filter(i => i >= 0);
    if (empty.length) game.board[empty[randomInt(empty.length)]] = randomInt(10) === 0 ? 4 : 2;
  }
  // Redibuja el tablero de 2048, la puntuación y guarda la partida.
  function render2048() {
    $("game2048-board").replaceChildren();
    game.board.forEach(n => {
      const cell = document.createElement("div"); cell.className = "game2048-cell";
      cell.dataset.value = String(n); cell.textContent = n || "";
      $("game2048-board").append(cell);
    });
    $("game2048-score").textContent = "Puntuación: " + game.score +
      (game.board.includes(2048) ? " · ¡Has llegado a 2048!" : "");
    const best = Number(read(record2048Key)) || 0;
    if (game.score > best) {
      store(record2048Key, game.score);
      justBeat2048 = game.score;
      celebrateRecord(highscore2048);
    }
    if (highscore2048) highscore2048.textContent = game.score > 0 && game.score === justBeat2048
      ? "¡Nuevo récord: " + game.score + "!"
      : "Récord: " + Math.max(best, game.score);
    store(key2048, game);
  }
  // Aplica la regla de fusión de una fila/columna del 2048 y suma los puntos.
  function slide(line) {
    const values = line.filter(Boolean), merged = [];
    for (let i = 0; i < values.length; i++) {
      if (i + 1 < values.length && values[i] === values[i + 1]) {
        merged.push(values[i] * 2); game.score += values[i] * 2; i++;
      } else merged.push(values[i]);
    }
    while (merged.length < 4) merged.push(0);
    return merged;
  }
  // Mueve todas las fichas en la dirección indicada y detecta el fin de partida.
  function move(direction) {
    const before = game.board.join(",");
    for (let k = 0; k < 4; k++) {
      const indexes = [];
      for (let j = 0; j < 4; j++) indexes.push(
        direction === "left" ? k*4+j : direction === "right" ? k*4+3-j :
        direction === "up" ? j*4+k : (3-j)*4+k
      );
      const result = slide(indexes.map(i => game.board[i]));
      indexes.forEach((i, j) => { game.board[i] = result[j]; });
    }
    if (before !== game.board.join(",")) spawn();
    render2048();
    if (!game.board.includes(0) && !game.board.some((n, i) =>
      (i % 4 < 3 && game.board[i + 1] === n) || (i < 12 && game.board[i + 4] === n)
    )) $("game2048-score").textContent += " · Fin de partida";
  }
  if (!game.board.some(Boolean)) { spawn(); spawn(); }
  render2048();
  document.querySelectorAll("[data-move]").forEach(button => button.addEventListener("click", () => move(button.dataset.move)));
  document.addEventListener("keydown", event => {
    if (!$("tab-ajedrez")?.classList.contains("active")) return;
    if (["INPUT", "TEXTAREA", "SELECT"].includes(document.activeElement?.tagName)) return;
    const directions = { ArrowUp: "up", ArrowDown: "down", ArrowLeft: "left", ArrowRight: "right" };
    if (directions[event.key]) { event.preventDefault(); move(directions[event.key]); }
  });
  $("game2048-new").addEventListener("click", () => {
    game = { board: Array(16).fill(0), score: 0 }; justBeat2048 = 0; spawn(); spawn(); render2048();
  });

  // Simon: secuencia local, aleatoriedad Web Crypto, récord guardado.
  const simonButtons = [...document.querySelectorAll("[data-simon]")];
  let sequence = [], cursor = 0, accepting = false, timerIds = [];
  const simonKey = "studyplan:simon:record:v1:" + email;
  // Devuelve el récord de rondas de Simon guardado para este usuario.
  const record = () => Number(read(simonKey)) || 0;
  const simonHighscore = $("simon-highscore");
  // Muestra el récord de rondas de Simon en la tarjeta del juego.
  function renderSimonRecord() {
    if (simonHighscore) simonHighscore.textContent = record() > 0 ? "Récord: " + record() + " rondas" : "";
  }
  renderSimonRecord();
  // Cancela los temporizadores pendientes y apaga los botones iluminados.
  function clearTimers() { timerIds.forEach(clearTimeout); timerIds = []; simonButtons.forEach(b => b.classList.remove("lit")); }
  // Enciende un botón de Simon durante un instante según la secuencia.
  function flash(index,delay) {
    timerIds.push(setTimeout(() => simonButtons[index].classList.add("lit"), delay));
    timerIds.push(setTimeout(() => simonButtons[index].classList.remove("lit"), delay + 440));
  }
  // Añade un paso a la secuencia, la reproduce y habilita la respuesta del jugador.
  function nextRound() {
    accepting = false; cursor = 0; sequence.push(randomInt(4));
    $("simon-status").textContent = "Ronda " + sequence.length + " · Observa la secuencia. Récord: " + record();
    sequence.forEach((value, i) => flash(value, 500 + i * 690));
    timerIds.push(setTimeout(() => { accepting = true; $("simon-status").textContent = "Ronda " + sequence.length + " · Repite la secuencia."; }, 500 + sequence.length * 690));
  }
  $("simon-start").addEventListener("click", () => {
    clearTimers(); sequence = []; cursor = 0; accepting = false; nextRound();
  });
  simonButtons.forEach((button, index) => button.addEventListener("click", () => {
    if (!accepting) return;
    button.classList.add("lit"); timerIds.push(setTimeout(() => button.classList.remove("lit"), 180));
    if (sequence[cursor] !== index) {
      accepting=false;
      $("simon-status").textContent="Fin de partida. Alcanzaste "+(sequence.length-1)+" rondas. Récord: "+record()+".";
      return;
    }
    cursor++;
    if (cursor===sequence.length) {
      accepting = false;
      const newRecord = sequence.length > record();
      store(simonKey, Math.max(record(), sequence.length));
      renderSimonRecord();
      if (newRecord && simonHighscore) {
        simonHighscore.textContent = "¡Nuevo récord: " + sequence.length + " rondas!";
        celebrateRecord(simonHighscore);
      }
      $("simon-status").textContent = "¡Correcto! Preparando siguiente ronda…";
      timerIds.push(setTimeout(nextRound, 900));
    }
  }));
})();
