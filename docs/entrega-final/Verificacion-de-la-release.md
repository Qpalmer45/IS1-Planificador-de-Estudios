# Verificación de la release

**Memoria, §§2.8 y 5.** La entrega oficial vence el **18 de diciembre de 2026** y se realiza con una release en GitHub. El **15 de diciembre** era el objetivo interno del Sprint Final. El equipo aplazó el alojamiento público; la evaluación se hace con el [arranque local](Memoria%20Final.md#cómo-ejecutar-studyplan-en-local).

## 1. Pruebas desde una copia limpia, en el commit candidato

Requisitos: Python con entorno virtual y Node.js 20 o superior. Anotar commit completo, fecha, versiones utilizadas y resultado real, sin reutilizar recuentos de otra revisión.

```bash
git clone https://github.com/Qpalmer45/IS1-Planificador-de-Estudios.git
cd IS1-Planificador-de-Estudios
git checkout --detach "$SHA_CANDIDATO"  # Definir SHA_CANDIDATO con el commit que se va a entregar.
python -m venv .venv
# Activar el entorno: source .venv/bin/activate (bash)
# En PowerShell: .\.venv\Scripts\Activate.ps1
python -m pip install -r requirements-dev.txt
python tests/run_tests.py
npm install
npm run test:frontend
```

El [ejecutor Python](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/blob/71afe39b8b328c2b9cf9e389a8bb32c5b976f55f/tests/run_tests.py) selecciona la base temporal antes de cargar la aplicación. Confirmar que no crea `todos.db` de desarrollo en la copia limpia. Jest usa un DOM simulado: pasar sus pruebas no demuestra que la web esté publicada ni que funcione igual en todos los navegadores. Si se publica cobertura, indicar comando, SHA y módulos medidos; no extrapolarla al repositorio completo. [Procedimiento de pruebas](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/blob/71afe39b8b328c2b9cf9e389a8bb32c5b976f55f/tests/README.md).

## 2. Resultados y alcance

**15/12/2026.** [Control de los seis criterios sobre el ZIP local de 0c373bf](Contraste-RTF.md). La comprobación de la release oficial queda pendiente.

| Fecha | Código probado | Entorno | Backend | Frontend | Aislamiento y límites |
|---|---|---|---:|---:|---|
| 08/12/2026 | [`71afe39`](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/tree/71afe39b8b328c2b9cf9e389a8bb32c5b976f55f) | Python 3.12.16; Node.js 24.22.3 | 216/216 (`python tests/run_tests.py`) | 166/166; 10 suites (`npm run test:frontend`) | Copia temporal sin `todos.db` de desarrollo al terminar. No incluye validación de la URL pública. |
| 14/12/2026 | HU27 y HU41 sobre `f8ca3d1`, integradas en [`dbb464c`](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/dbb464c9c267b4e22e73d20352a8ed7e6fcfd97f) | Ejecución registrada en [tests/README.md](../../tests/README.md#resultados-registrados) | 219/219 | 171/171; 10 suites | Son los resultados del cambio, no una confirmación de la etiqueta final. |

| Requisito | Evidencia automatizada | Comprobación manual de la candidata |
|---|---|---|
| HU01, borrado (G5-04) | Desde la raíz de un clon con historial completo, ejecutar [`python tests/verificar_g5_04.py`](../../tests/verificar_g5_04.py) por separado. Crea una base temporal con `1654226` y prueba su copia con la versión actual. | Con datos de prueba, borrar una materia con tarea y entrega. Tras recargar, ambas deben seguir sin asignatura. Intentar borrar otra con examen y comprobar que conserva la materia y sus actividades. |
| HU27, gestión, búsqueda y pertenencia | [API](../../tests/test_app.py) y [búsqueda y filtros](../../tests/app.test.js) | Crear, editar y completar notas. Combinar texto y estado, comprobar el aviso sin coincidencias y borrar el texto. Recargar y verificar el aislamiento con otra cuenta. |
| HU41, métricas de Inicio | [Reglas de distribución](../../tests/test_dashboard_layout.py) | Comprobar en ambos temas una columna a 375 y 430 px, dos a 768 y 1366 px y cuatro a 1920 px, sin solapamientos. |
| HU04/HU06, fechas y horario | [Objetivos](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/blob/71afe39b8b328c2b9cf9e389a8bb32c5b976f55f/tests/test_objetivos_semanales.py) y [reparto](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/blob/71afe39b8b328c2b9cf9e389a8bb32c5b976f55f/tests/test_reparto_horas.py) | Crear una asignatura, una entrega y un examen. Generar el horario con un bloqueo y verificar el descanso, el objetivo y el tiempo extra. |
| Minijuegos, L-01 | [Cinco casos Jest](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/blob/71afe39b8b328c2b9cf9e389a8bb32c5b976f55f/tests/mini-games.test.js) | En navegador, abrir Sudoku, reiniciar 2048 y comenzar Simon; registrar URL y resultado por juego. No confundir estos casos con la validación íntegra de sus HU. |
| SQLite y arranque | [Pruebas de migración](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/blob/71afe39b8b328c2b9cf9e389a8bb32c5b976f55f/tests/test_app.py) y [guía de despliegue](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/blob/71afe39b8b328c2b9cf9e389a8bb32c5b976f55f/docs/DESPLIEGUE_GRATUITO.md) | En una copia de la base, verificar que los datos sobreviven a la actualización y un reinicio de la aplicación. |

## 3. Lista de comprobación antes de publicar

- [ ] El SHA probado y el objetivo de la etiqueta coinciden. Descargar el ZIP de la candidata, iniciar la app en local y comprobar el registro y el acceso a Inicio.
- [ ] La app arranca en local sin depuración. No incluir secretos, bases de datos reales ni credenciales reutilizables en la release.
- [ ] La memoria abre desde la release, enlaza evidencias accesibles al profesorado y contiene las RTF realizadas y recibidas, con acciones de seguimiento.
- [ ] Desde una sesión sin iniciar sesión se puede descargar el código, abrir la memoria y consultar los enlaces públicos. Para el tablero privado, usar el [extracto con issues públicas](Extracto-del-tablero.md).
- [ ] Registrar el resultado antes de publicar: etiqueta, SHA, fecha, resultado backend/frontend, arranque local, pruebas manuales y revisor real. Mantener como pendientes los puntos que no se hayan ejecutado.

**Ficha del cierre:** `Etiqueta · SHA · fecha · backend · frontend · URL/arranque · resultado manual · revisión`. Un fallo repetible se registra con pasos, resultado esperado y observado antes de decidir si bloquea la release.
