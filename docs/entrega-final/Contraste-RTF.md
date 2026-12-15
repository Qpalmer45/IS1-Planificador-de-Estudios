# Cierre de los cuatro hallazgos de las RTF

**15 de diciembre de 2026 · Grupo 6** · [Seguimiento de las RTF](../rtf/Seguimiento.md)

## G4-M-07 · Seis criterios comprobados en la versión candidata

Se extrajo en un directorio vacío el ZIP generado con `git archive --format=zip 0c373bf` sobre [la revisión del 15 de diciembre](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/0c373bf5a297c9198297fadec56011d55bb27e7a). SHA-256 del archivo local `ed742ca3a06b4c1a75d681f72e0583695b982b7a977589f0391728aeb736b70a`. Es posterior a la [corrección del Sudoku](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/494dbdfb01ba228c71126b3a78f8fcc01f3925c6). Los seis [umbrales](../tecnica/01-Alcance-y-funcionalidades.md#4-criterios-de-calidad-del-producto) se cumplen en esta copia. **Cerrado por excepción.** La repetición sobre el ZIP oficial se mantiene como control de entrega independiente por el bajo impacto de dejarla fuera de esta RTF.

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

| Ficha | Evidencias de la aportación | Confirmación comunicada por el Product Owner |
|---|---|---|
| 7.1 Joaquín | [Motor semanal](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/61843cdb70c03c60ba9c89199f34bc55ab648fc6) y [seguimiento de riesgos](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/7d00269ce9aa1184b50dd159106cb2739ada4a96) | Confirmada · 15/12 |
| 7.2 Antonio | [Integración de cuentas](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/ec773607fc67b49f1b234e9fadfc393b71b72c44) y [revisión del alcance](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/94f01921d5fa379267c6e6ddc43108d900c70e31) | Confirmada · 15/12 |
| 7.3 Yong Sheng | [Gestión de asignaturas](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/f25fad8ba4328dfcfccb95b6efd3254a694eb84f) y [aislamiento de la base de pruebas](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/f45cf9d2ea0b31df62c20c3cb88b37e97b1fb8c0) | Confirmada · 15/12 |
| 7.4 Andrés | [Seguimiento de las RTF](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/3969350bc651696a11c47c629e56d39fd765da96) y [prueba del aviso con asignatura](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/eb3ecc78f3b8eec10ddc8514b41a14df56b13709) | Confirmada · 15/12 |
| 7.5 Pablo | [Horario y festivos](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/bf8af39a954acca71c25ebf6f1a7f66e44785265) y [separación del backend](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/6b0a96d73e3100d83e1570ee97f3a22d477a63c8) | Confirmada · 15/12 |

El [acta de UniMovil](../rtf/Acta_RTF_UniMovil_Revision_Documental.md) identifica a Joaquín como jefe de revisión y registrador y a Yong Sheng como revisor. La ficha 7.1 se ha ajustado a esos roles. La confirmación comunicada corresponde al contenido aportado por los integrantes antes de esta edición.

**Ambas entradas verificadas.** El 15/12/2026 el Product Owner comunicó que cada integrante había confirmado su ficha. La fecha corresponde a la comunicación conjunta. No se dispone aquí de enlaces individuales a esas confirmaciones.

## G5-29 · Decisiones y ejecución de medidas

La [matriz por sprint](Matriz-de-evidencias.md) enlaza las medidas con sus autores y fechas. La redistribución de trabajo tras el Sprint 1 y la prioridad dada a los datos académicos durante el Sprint 4 siguen sin una fuente que identifique a quienes lo acordaron. **Cerrado por excepción.** Se acepta esta limitación por su bajo impacto. Se conservan las medidas comprobadas y las decisiones sin atribución individual.
