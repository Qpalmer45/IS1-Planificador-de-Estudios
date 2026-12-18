"use strict";
(() => {
  const form = document.getElementById("plan-form");
  if (!form) return;
  const feedback = document.getElementById("plan-feedback");
  const week = document.getElementById("plan-week");
  const summary = document.getElementById("plan-summary");
  const dateInput = document.getElementById("plan-fecha");
  // La API valida las fechas según el calendario de Madrid.
  const parts = new Intl.DateTimeFormat("es-ES", {
    timeZone: "Europe/Madrid", year: "numeric", month: "2-digit", day: "2-digit"
  }).formatToParts(new Date());
  const part = type => parts.find(p => p.type === type).value;
  const today = [part("year"), part("month"), part("day")].join("-");
  dateInput.value = today;
  const dayOffset = n => new Date(Date.parse(today) + n * 86400000).toISOString().slice(0, 10);
  dateInput.min = dayOffset(-7);
  dateInput.max = dayOffset(365);
  function showStatus(message, failed = false) {
    feedback.classList.toggle("error", failed);
    feedback.style.display = "block";
    feedback.textContent = message;
  }

  // Persistencia por usuario en este navegador.
  const userEmail = document.getElementById("user-email-display")?.textContent?.trim();
  const storageKey = userEmail ? "studyplan:plan-semanal:v1:" + userEmail : null;
  const fields = ["plan-fecha", "plan-desde", "plan-hasta", "plan-duracion", "plan-descanso"];


  // Compromisos puntuales de la semana, guardados por usuario y fecha en este navegador.
  const blockForm = document.getElementById("plan-block-form");
  const blockCalendar = document.getElementById("plan-block-calendar");
  const blockDate = document.getElementById("plan-block-date");
  let selectedSlot = null;
  const blockFeedback = document.getElementById("plan-block-feedback");
  const blocksKey = userEmail ? "studyplan:bloqueos:v1:" + userEmail : null;
  let blocks = [];
  try {
    const saved = blocksKey ? JSON.parse(localStorage.getItem(blocksKey) || "[]") : [];
    if (Array.isArray(saved)) blocks = saved.filter(b => b && typeof b.fecha === "string" && typeof b.motivo === "string");
  } catch (_) { blocks = []; }

  // Devuelve las fechas de los siete días que componen la semana a partir de la fecha elegida.
  function weekDates() {
    const base = new Date(dateInput.value + "T12:00:00");
    if (Number.isNaN(base.getTime())) return [];
    return Array.from({ length: 7 }, (_, i) => {
      const d = new Date(base);
      d.setDate(base.getDate() + i);
      return { date: d.getFullYear() + "-" + String(d.getMonth() + 1).padStart(2, "0") + "-" + String(d.getDate()).padStart(2, "0"),
        label: d.toLocaleDateString("es-ES", { weekday: "short", day: "numeric", month: "short" }) };
    });
  }

  // Guarda la lista de bloqueos en localStorage para este usuario.
  function persistBlocks() {
    if (!blocksKey) return;
    try { localStorage.setItem(blocksKey, JSON.stringify(blocks)); }
    catch (_) { blockFeedback.textContent = "No se pudieron guardar los bloqueos en este navegador."; }
  }

  // Dibuja el selector de día y la mini-cuadrícula semanal con las franjas bloqueadas.
  function renderBlocks() {
    const days = weekDates();
    const previous = blockDate.value;
    blockDate.replaceChildren();
    blockCalendar.replaceChildren();
    for (const day of days) {
      const option = document.createElement("option");
      option.value = day.date;
      option.textContent = day.label;
      blockDate.append(option);
    }
    if (days.some(d => d.date === previous)) blockDate.value = previous;
    else if (days.length) blockDate.value = days[0].date;

    const grid = document.createElement("div");
    grid.className = "plan-mini-grid";
    const corner = document.createElement("div");
    corner.className = "plan-mini-corner";
    corner.textContent = "Hora";
    grid.append(corner);
    for (const day of days) {
      const header = document.createElement("button");
      header.type = "button";
      header.className = "plan-mini-day";
      header.textContent = day.label;
      header.dataset.date = day.date;
      header.setAttribute("aria-label", "Seleccionar " + day.label);
      header.addEventListener("click", () => {
        blockDate.value = day.date;
        selectedSlot = null;
        renderBlocks();
      });
      if (blockDate.value === day.date) header.classList.add("selected");
      grid.append(header);
    }
    for (let hour = 8; hour < 23; hour++) {
      const time = String(hour).padStart(2, "0") + ":00";
      const next = String(hour + 1).padStart(2, "0") + ":00";
      const timeLabel = document.createElement("div");
      timeLabel.className = "plan-mini-hour";
      timeLabel.textContent = time;
      grid.append(timeLabel);
      for (const day of days) {
        const cell = document.createElement("button");
        cell.type = "button";
        cell.className = "plan-mini-slot";
        cell.dataset.date = day.date;
        cell.dataset.hour = time;
        const overlapping = blocks.filter(b => b.fecha === day.date && b.inicio < next && b.fin > time);
        cell.textContent = overlapping.length ? overlapping.map(b => b.motivo).join(", ") : "+";
        cell.title = overlapping.length ? overlapping.map(b => b.inicio + "–" + b.fin + " " + b.motivo).join("; ") : "Bloquear " + day.label + " a las " + time;
        cell.setAttribute("aria-label", cell.title);
        if (overlapping.length) cell.classList.add("occupied");
        if (selectedSlot && selectedSlot.date === day.date && selectedSlot.hour === time) cell.classList.add("selected");
        cell.addEventListener("click", () => {
          blockDate.value = day.date;
          document.getElementById("plan-block-start").value = time;
          document.getElementById("plan-block-end").value = next;
          selectedSlot = { date: day.date, hour: time };
          renderBlocks();
          blockFeedback.textContent = "Seleccionado " + day.label + " de " + time + " a " + next + ". Puedes ampliar las horas y escribir el motivo.";
        });
        grid.append(cell);
      }
    }
    blockCalendar.append(grid);
    const list = document.createElement("div");
    list.className = "plan-mini-block-list";
    for (const day of days) {
      for (const b of blocks.filter(x => x.fecha === day.date).sort((x, y) => x.inicio.localeCompare(y.inicio))) {
        const item = document.createElement("div");
        item.className = "plan-block-item";
        const detail = document.createElement("span");
        detail.textContent = day.label + " · " + b.inicio + "–" + b.fin + " · " + b.motivo;
        const remove = document.createElement("button");
        remove.type = "button";
        remove.textContent = "Quitar";
        remove.setAttribute("aria-label", "Quitar " + b.motivo + " del " + day.label);
        remove.addEventListener("click", () => {
          blocks = blocks.filter(x => x.id !== b.id);
          selectedSlot = null;
          persistBlocks();
          renderBlocks();
          blockFeedback.textContent = "Compromiso eliminado.";
        });
        item.append(detail, remove);
        list.append(item);
      }
    }
    blockCalendar.append(list);
  }

  dateInput.addEventListener("change", () => { selectedSlot = null; renderBlocks(); });
  blockDate.addEventListener("change", () => { selectedSlot = null; renderBlocks(); });
  blockForm.addEventListener("submit", event => {
    event.preventDefault();
    const fecha = blockDate.value;
    const inicio = document.getElementById("plan-block-start").value;
    const fin = document.getElementById("plan-block-end").value;
    const motivo = document.getElementById("plan-block-reason").value.trim();
    if (!weekDates().some(d => d.date === fecha) || !inicio || !fin || inicio >= fin || !motivo) {
      blockFeedback.textContent = "Comprueba el día, las horas y el motivo.";
      return;
    }
    blocks.push({ id: String(Date.now()) + "-" + Math.random(), fecha, inicio, fin, motivo });
    persistBlocks();
    selectedSlot = null;
    renderBlocks();
    blockFeedback.textContent = "Franja bloqueada. Se tendrá en cuenta al generar el horario.";
    document.getElementById("plan-block-reason").value = "";
  });
  renderBlocks();

  // =====================================================
  // HU16: Perfil y preferencias de aprendizaje
  // =====================================================
  const prefForm = document.getElementById("preferencias-estudio-form");
  const prefDuracion = document.getElementById("pref-duracion-sesion");
  const prefFranja = document.getElementById("pref-franja-concentracion");
  const prefEstado = document.getElementById("pref-estudio-estado");
  let duracionGeneradorModificada = false;

  const planDuracionInput = document.getElementById("plan-duracion");
  if (planDuracionInput) {
    planDuracionInput.addEventListener("input", () => {
      duracionGeneradorModificada = true;
    });
  }

  // Descarga las preferencias de estudio y rellena el formulario y la duración del generador.
  async function cargarPreferenciasEstudio() {
    try {
      const res = await fetch("/api/preferencias-estudio", { credentials: "same-origin" });
      if (!res.ok) return;
      const data = await res.json();
      if (prefDuracion) prefDuracion.value = data.duracion_sesion_preferida;
      if (prefFranja) prefFranja.value = data.franja_concentracion;
      if (planDuracionInput && !duracionGeneradorModificada) {
        planDuracionInput.value = data.duracion_sesion_preferida;
      }
    } catch (_) {
      // Si falla la petición no bloqueamos la interfaz
    }
  }

  if (prefForm) {
    cargarPreferenciasEstudio();

    prefForm.addEventListener("submit", async event => {
      event.preventDefault();
      if (prefEstado) {
        prefEstado.textContent = "";
        prefEstado.className = "";
      }
      const dur = Number(prefDuracion?.value);
      if (!Number.isInteger(dur) || dur < 15 || dur > 240) {
        if (prefEstado) {
          prefEstado.textContent = "La duración debe ser un entero entre 15 y 240 minutos.";
          prefEstado.className = "error";
        }
        return;
      }
      const franja = prefFranja?.value;
      try {
        const res = await fetch("/api/preferencias-estudio", {
          method: "PUT",
          credentials: "same-origin",
          headers: { "Content-Type": "application/json" },
          body: JSON.stringify({
            duracion_sesion_preferida: dur,
            franja_concentracion: franja
          })
        });
        const data = await res.json();
        if (!res.ok) {
          if (prefEstado) {
            prefEstado.textContent = data.error || "Error al guardar las preferencias.";
            prefEstado.className = "error";
          }
          return;
        }
        if (prefEstado) {
          prefEstado.textContent = "Preferencias guardadas correctamente.";
          prefEstado.className = "";
        }
        if (planDuracionInput) {
          planDuracionInput.value = data.duracion_sesion_preferida;
        }
      } catch (_) {
        if (prefEstado) {
          prefEstado.textContent = "No se pudo conectar con el servidor.";
          prefEstado.className = "error";
        }
      }
    });
  }

  // El dashboard es una vista del MISMO plan persistido, no una segunda copia.
  const homeContent = document.getElementById("home-study-plan-content");
  const homeSummary = document.getElementById("home-study-plan-summary");

  // Muestra el plan guardado como resumen semanal dentro de la pestaña Inicio.
  function renderHomePlan(plan) {
    if (!homeContent || !homeSummary) return;
    homeContent.replaceChildren();
    if (!plan || !Array.isArray(plan.dias) || plan.dias.length !== 7) {
      homeSummary.textContent = "Organiza tu semana y consulta tus sesiones desde Inicio.";
      const empty = document.createElement("div");
      empty.className = "home-study-plan-empty";
      empty.append(text("p", "Aún no has generado tu plan de estudio."));
      const button = document.createElement("button");
      button.type = "button";
      button.className = "primary-btn";
      button.addEventListener("click", () => document.querySelector('.tab-btn[data-tab="planificador"]')?.click());
      button.textContent = "Generar mi plan";
      empty.append(button);
      homeContent.append(empty);
      return;
    }
    const total = plan.dias.reduce((n, day) => n + (Array.isArray(day.sesiones) ? day.sesiones.length : 0), 0);
    const minutes = plan.dias.reduce((n, day) => n + (Array.isArray(day.sesiones) ? day.sesiones.reduce((sum, item) => sum + minutosDeHora(item.fin) - minutosDeHora(item.inicio), 0) : 0), 0);
    homeSummary.textContent = total + " sesiones · " + (minutes/60).toLocaleString("es-ES",{maximumFractionDigits:2}) + " horas planificadas";
    const grid = document.createElement("div");
    grid.className = "home-study-plan-grid";
    for (const day of plan.dias) {
      const card = document.createElement("article");
      card.className = "home-study-plan-day";
      card.append(text("h4", String(day.dia || "") + " · " + String(day.fecha || "")));
      if (day.libre) card.append(text("p", "Día bloqueado", "plan-empty"));
      else if (!Array.isArray(day.sesiones) || !day.sesiones.length) card.append(text("p", "Sin sesiones", "plan-empty"));
      else for (const session of day.sesiones) {
        const item = document.createElement("div");
        item.className = "home-study-plan-session";
        item.append(text("span", session.inicio + "–" + session.fin, "plan-session-time"));
        item.append(text("strong", session.asignatura || "Estudio"));
        if (session.actividad) item.append(text("small", (session.tipo || "Actividad") + ": " + session.actividad));
        card.append(item);
      }
      grid.append(card);
    }
    homeContent.append(grid);
  }

  // Persiste los parámetros y el plan generado en localStorage para restaurarlos después.
  function guardarPlan(plan) {
    if (!storageKey) return;
    try {
      const parametros = Object.fromEntries(fields.map(id => [id, document.getElementById(id).value]));
      localStorage.setItem(storageKey, JSON.stringify({ parametros, plan }));
    } catch (_) {
      feedback.textContent = "Horario generado, pero el navegador no permite guardarlo.";
    }
  }

  // Recupera el último plan guardado, restaura los parámetros del formulario y lo vuelve a dibujar.
  function restaurarPlan() {
    if (!storageKey) return;
    try {
      const guardado = JSON.parse(localStorage.getItem(storageKey) || "null");
      if (!guardado || !guardado.plan || !Array.isArray(guardado.plan.dias) || guardado.plan.dias.length !== 7) return;
      const start = guardado.parametros?.["plan-fecha"] || today;
      const expired = start < dayOffset(-6) || start > dateInput.max || !Number.isFinite(Date.parse(start));
      for (const id of fields) {
        if (expired && id === "plan-fecha") continue;
        if (typeof guardado.parametros?.[id] === "string") document.getElementById(id).value = guardado.parametros[id];
      }
      renderBlocks();
      if (expired) {
        showStatus("El horario guardado está fuera de fecha. Se ha seleccionado hoy. Pulsa Generar horario para actualizarlo.");
        return;
      }
      render(guardado.plan);
      renderHomePlan(guardado.plan);
      feedback.textContent = "Último horario recuperado. Si cambiaste asignaturas u objetivos, vuelve a generarlo.";
    } catch (_) {
      // Un almacenamiento vacío o dañado no impide generar un horario nuevo.
    }
  }

  // Crea un elemento DOM con el texto indicado, evitando la inyección de HTML.
  function text(tag, value, className) {
    const node = document.createElement(tag);
    node.textContent = value;
    if (className) node.className = className;
    return node;
  }

  // Convierte una hora 'HH:MM' a minutos desde medianoche.
  function minutosDeHora(hora) {
    const [horas, minutos] = hora.split(":").map(Number);
    return horas * 60 + minutos;
  }

  // Dibuja la semana completa: una tarjeta por día con sus sesiones, bloqueos y descansos.
  function render(plan) {
    week.replaceChildren();
    summary.textContent = plan.total_sesiones
      ? plan.total_sesiones + " sesiones · " + (plan.dias.reduce((total, day) => total + day.sesiones.reduce((minutes, session) => {
          const [h1, m1] = session.inicio.split(":").map(Number);
          const [h2, m2] = session.fin.split(":").map(Number);
          return minutes + (h2 * 60 + m2) - (h1 * 60 + m1);
        }, 0), 0) / 60).toLocaleString("es-ES", { maximumFractionDigits: 2 }) + " horas planificadas"
      : "No se han encontrado sesiones. Añade asignaturas o amplía la franja horaria.";
    const faltan = Object.values(plan.deficit_minutos_por_asignatura || {}).reduce((a, b) => a + b, 0)
      + Object.values(plan.deficit_minutos_por_actividad || {}).reduce((a, b) => a + b, 0);
    if (faltan) summary.textContent += " · No han cabido " + faltan + " minutos de los objetivos semanales.";
    for (const materia of plan.objetivos_asignaturas || []) {
      const asignados = plan.minutos_por_asignatura[materia.id];
      const extra = Math.max(0, asignados - materia.minutos);
      const objetivo = materia.minutos ? "objetivo " + materia.minutos + " min" : "reparto automático";
      const detalle = materia.minutos && extra ? " (" + extra + " adicionales)" : "";
      summary.append(text("div", materia.nombre + " · " + objetivo + " · " + asignados + " min asignados" + detalle));
    }
    for (const day of plan.dias) {
      const card = document.createElement("section");
      card.className = "plan-day";
      card.append(text("h3", day.dia + " · " + day.fecha));
      if (day.libre) card.append(text("p", "Día bloqueado en tu horario", "plan-empty"));
      if (!day.libre && !day.sesiones.length) card.append(text("p", "Sin sesiones", "plan-empty"));
      const entries = [
        ...day.sesiones.map(session => ({ inicio: session.inicio, session })),
        ...(day.bloqueos || []).map(block => ({ inicio: block.inicio, block })),
      ].sort((a, b) => a.inicio.localeCompare(b.inicio));
      const descanso = Number(document.getElementById("plan-descanso").value);
      for (let index = 0; index < entries.length; index += 1) {
        const entry = entries[index];
        const block = document.createElement("div");
        if (entry.block) {
          block.className = "plan-session plan-block-result";
          block.append(text("span", entry.block.inicio + "–" + entry.block.fin, "plan-session-time"));
          block.append(text("strong", entry.block.motivo));
        } else {
          block.className = "plan-session";
          block.append(text("span", entry.session.inicio + "–" + entry.session.fin, "plan-session-time"));
          block.append(text("strong", entry.session.asignatura));
          if (entry.session.actividad) block.append(text("small", entry.session.tipo + ": " + entry.session.actividad));
        }
        card.append(block);

        const siguiente = entries[index + 1];
        if (
          entry.session
          && siguiente?.session
          && descanso > 0
          && minutosDeHora(siguiente.session.inicio) - minutosDeHora(entry.session.fin) === descanso
        ) {
          const rest = document.createElement("div");
          rest.className = "plan-session plan-rest";
          rest.append(text("span", entry.session.fin + "–" + siguiente.session.inicio, "plan-session-time"));
          rest.append(text("strong", "Descanso"));
          card.append(rest);
        }
      }
      week.append(card);
    }
  }

  renderHomePlan(null);
  restaurarPlan();

  form.addEventListener("submit", async event => {
    event.preventDefault();
    showStatus("Generando horario…");
    const params = {
      inicio: dateInput.value,
      desde: document.getElementById("plan-desde").value,
      hasta: document.getElementById("plan-hasta").value,
      duracion: document.getElementById("plan-duracion").value,
      descanso: document.getElementById("plan-descanso").value,
      bloqueos: blocks.filter(b => weekDates().some(d => d.date === b.fecha)).map(({ fecha, inicio, fin, motivo }) => ({ fecha, inicio, fin, motivo })),
      franja_concentracion: document.getElementById("pref-franja-concentracion")?.value || "sin_preferencia"
    };
    const button = form.querySelector('button[type="submit"]');
    button.disabled = true;
    try {
      const response = await fetch("/api/plan/semana", { method: "POST", credentials: "same-origin", headers: { "Content-Type": "application/json" }, body: JSON.stringify(params) });
      if (response.status === 401 || response.redirected) throw new Error("Vuelve a iniciar sesión para generar el horario.");
      const data = await response.json().catch(() => { throw new Error("Respuesta inesperada del servidor. Comprueba la terminal de Flask."); });
      if (!response.ok) throw new Error(data.error || "No se pudo generar el plan.");
      render(data);
      renderHomePlan(data);
      showStatus(data.total_sesiones ? "Horario generado y conservado en este navegador." : "Sin sesiones. Revisa las asignaturas, la disponibilidad y los días bloqueados.");
      guardarPlan(data);
    } catch (error) {
      showStatus(error.message || "No se pudo conectar con el servidor.", true);
    } finally {
      button.disabled = false;
    }
  });
})();
