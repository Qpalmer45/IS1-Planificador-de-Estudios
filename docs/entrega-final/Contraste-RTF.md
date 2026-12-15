# Verificación de los cuatro hallazgos pendientes

**15 de diciembre de 2026 · Grupo 6** · [Seguimiento de las RTF](../rtf/Seguimiento.md)

## G4-M-07 · Seis criterios comprobados en la versión candidata

Se extrajo en un directorio vacío el ZIP generado con `git archive --format=zip 0c373bf` sobre [la revisión del 15 de diciembre](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/0c373bf5a297c9198297fadec56011d55bb27e7a). SHA-256 del archivo local `ed742ca3a06b4c1a75d681f72e0583695b982b7a977589f0391728aeb736b70a`. Es posterior a la [corrección del Sudoku](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/494dbdfb01ba228c71126b3a78f8fcc01f3925c6). Los seis [umbrales](../tecnica/01-Alcance-y-funcionalidades.md#4-criterios-de-calidad-del-producto) se cumplen en esta copia. Para cerrar la incidencia queda repetir el control en el ZIP oficial y registrar etiqueta, SHA y resultados.

| Control | Procedimiento y resultado observado |
|---|---|
| CQ01 · Privacidad | Dos cuentas en una base temporal. La segunda vio listas vacías y sus preferencias predeterminadas. Consultar la asignatura de la primera y modificar su tarea devolvió 404 en ambos casos. Los datos originales se conservaron. |
| CQ02 · Contraseñas | Se registraron dos cuentas por API. Los dos hashes de SQLite se validaron con `check_password_hash` y la contraseña de cada cuenta. Resultado 2/2. |
| CQ03 · Persistencia | Se guardaron Álgebra (120 min), una entrega de 30 min y la preferencia de 45 min por la tarde. Tras cerrar sesión, iniciar otro proceso con la misma base y volver a entrar, las tres respuestas JSON coincidieron íntegramente. |
| CQ04 · Validación | Se repitió la suite de Python contando las respuestas de Flask. Hubo 134 respuestas 400 y ninguna 500. Los dos 503 corresponden a fallos externos simulados en [ajedrez](../../tests/test_chess_api.py) y [escudos](../../tests/test_escudos.py). Enviar un objeto vacío a tareas, asignaturas y registro devolvió 400 con un mensaje específico en cada caso. |
| CQ05 · Inicio | Chromium 158, altura de 900 px, anchos de 375, 430, 768, 1366 y 1920 px, en claro y oscuro. En las 10 combinaciones el ancho del documento coincidió con el de la ventana. Se midieron los hijos visibles de `#tab-inicio` y las tarjetas `.metric-card` (8 elementos por caso). Sin desbordamiento ni solapamiento entre hermanos con tolerancia de 1 px. |
| CQ06 · Pruebas y cobertura | 219/219 en Python y 175/175 en Jest (10 suites). De 1.428 sentencias de aplicación, 86 quedaron sin ejecutar. Cobertura del 93,98 %, superior al 90 % exigido. |

Para repetir CQ06 en Linux desde la raíz de la extracción, con las dependencias de desarrollo instaladas, se utilizaron estos comandos. La cobertura incluye los módulos extraídos del servidor y excluye las propias pruebas.

```bash
python -m coverage run -m tests.run_tests
python -m coverage report --precision=2 app.py planificador.py backend/*.py
npm test
```

## G4-L-09 y G5-15 · Contraste de las cinco fichas

Los dos informes plantean el mismo problema. Se cotejó el [apartado 7 de la memoria en la versión revisada](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/blob/0c373bf5a297c9198297fadec56011d55bb27e7a/docs/entrega-final/Memoria%20Final.md) con dos aportaciones de cada persona. La revisión de una ficha por su autor y la confirmación de su versión completa son actuaciones distintas.

| Ficha | Evidencias de la aportación | Confirmación expresa del texto completo |
|---|---|---|
| 7.1 Joaquín | [Motor semanal](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/61843cdb70c03c60ba9c89199f34bc55ab648fc6) y [seguimiento de riesgos](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/7d00269ce9aa1184b50dd159106cb2739ada4a96) | Pendiente |
| 7.2 Antonio | [Integración de cuentas](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/ec773607fc67b49f1b234e9fadfc393b71b72c44) y [revisión del alcance](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/94f01921d5fa379267c6e6ddc43108d900c70e31) | Pendiente |
| 7.3 Yong Sheng | [Gestión de asignaturas](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/f25fad8ba4328dfcfccb95b6efd3254a694eb84f) y [aislamiento de la base de pruebas](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/f45cf9d2ea0b31df62c20c3cb88b37e97b1fb8c0) | Pendiente |
| 7.4 Andrés | [Seguimiento de las RTF](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/3969350bc651696a11c47c629e56d39fd765da96) y [prueba del aviso con asignatura](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/eb3ecc78f3b8eec10ddc8514b41a14df56b13709) | Pendiente |
| 7.5 Pablo | [Horario y festivos](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/bf8af39a954acca71c25ebf6f1a7f66e44785265) y [separación del backend](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/6b0a96d73e3100d83e1570ee97f3a22d477a63c8) | Pendiente |

Antes de confirmar 7.1 y 7.3 conviene aclarar la mención a Diego en 7.1. El [acta de UniMovil](../rtf/Acta_RTF_UniMovil_Revision_Documental.md) identifica a Joaquín y Yong Sheng. Si hubo colaboración adicional fuera de la reunión, debe distinguirse de los roles del acta.

Para cerrar las dos entradas basta un registro por persona. Cada integrante puede confirmar en un comentario o commit propio «He revisado mi apartado 7.x de la memoria en el commit … y confirmo las aportaciones propias y compartidas», o indicar qué debe corregirse. Sustituir cada pendiente por la fecha y el enlace a la confirmación de la versión corregida.

## G5-29 · Decisiones y ejecución de medidas

La [matriz por sprint](Matriz-de-evidencias.md) enlaza las medidas con sus autores y fechas. La redistribución de trabajo tras el Sprint 1 y la prioridad dada a los datos académicos durante el Sprint 4 siguen sin una fuente que identifique a quienes lo acordaron. Para cerrar el seguimiento hay que documentar el acuerdo individual o colectivo y su fuente en el [registro de riesgos](Gestión%20de%20riesgos.md).
