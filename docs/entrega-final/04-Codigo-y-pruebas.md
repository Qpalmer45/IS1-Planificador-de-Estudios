# 4. Código y pruebas del Planificador de Estudios

Este documento amplía el [apartado 5 de la Memoria Final](Memoria%20Final.md#5-código) y conserva la tabla de trazabilidad. Los recuentos se interpretan con el commit que se probó; no son resultados de cualquier versión de `main`.


El generador puede responder correctamente a una petición y, aun así, proponer más horas de las que caben en la semana. Por eso el proyecto comprueba por separado el cálculo del plan, las operaciones que modifican datos y lo que ve el alumno en pantalla. Este apartado recoge el diseño de esas pruebas, su uso durante el desarrollo y los resultados obtenidos el 8 de diciembre sobre la [revisión examinada](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/tree/26baf822d76241a5338293ce93e35c86f7b75df6).

## Diseño y elección de casos

| Parte del producto | Cómo se comprueba | Ejemplo y resultado esperado |
|---|---|---|
| Motor de planificación | Pruebas unitarias con `unittest`. Se llama a la función de reparto con una semana fija y datos construidos para el caso. | Una asignatura pide 600 minutos. Con siete huecos de una hora, el resultado debe contener 420 minutos asignados y 180 de déficit. El caso comprueba ambas cantidades. [Prueba del reparto](../../tests/test_reparto_horas.py) |
| API y persistencia | Pruebas de integración con el cliente de Flask y SQLite temporal. Se ejercita la ruta con datos conocidos y se comprueba su efecto. | En HU04 se prueban ayer, hoy y mañana tanto al crear como al editar actividades. Para una migración se parte de un esquema antiguo y se comprueba la conservación de datos después de inicializarlo dos veces. [Pruebas de la aplicación](../../tests/test_app.py) |
| Interfaz semanal | Jest ejecuta el JavaScript con un documento simulado por jsdom. Las respuestas HTTP se controlan desde la prueba. | Si falla la regeneración de un horario, el alumno debe conservar el anterior. Otro caso comprueba que al recargar se recuperen tanto las sesiones como sus parámetros. [Pruebas del plan](../../tests/plan.test.js) |

## Cómo se utilizaron durante el desarrollo

El historial deja ver tres usos distintos. Al incorporar los descansos al plan se añadieron pruebas sobre su representación en pantalla. Al cambiar el formulario de asignaturas se actualizaron las aserciones para comprobar que la petición enviase el valor previsto para el color automático. Y al detectar un problema de aislamiento en la revisión técnica, se corrigió el propio ejecutor: ahora configura una base temporal antes de importar las pruebas y verifica qué archivo está utilizando Flask. Esta última comprobación protege los datos de desarrollo incluso cuando la aplicación inicializa el esquema al arrancar. [Descansos](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/f055f10) · [Edición de asignaturas](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/4e996cb) · [Aislamiento de SQLite](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/commit/f45cf9d)

## Resultados y alcance de la cobertura

La tabla completa de ejecuciones, con fecha y commit, está en [tests/README.md](../../tests/README.md#resultados-registrados). El 14/12/2026, con los cambios de HU27 y HU41 sobre `f8ca3d1`, pasaron 219 pruebas de Python y 171 de Jest.

| Comprobación sobre `26baf82` | Resultado |
|---|---|
| Backend con el ejecutor del proyecto | 216 pruebas superadas |
| Frontend con Jest | 166 pruebas superadas en 10 suites |
| Cobertura de sentencias de Python sobre `app.py`, `planificador.py` y `backend/` | 1.341 de 1.427 sentencias ejecutadas, 86 sin ejecutar (94 % redondeado) |

El desglose ayuda a interpretar el total. El motor de planificación alcanzó el 97 % y el módulo compartido `backend/utils.py` quedó en el 76 % (15 de 62 sentencias sin ejecutar). Esta medición incluye las rutas separadas por dominio. Mide sentencias ejecutadas; la cobertura de ramas y la de JavaScript quedan fuera de ese porcentaje.

El recuento de Jest también requiere una precisión. En la revisión examinada, el caso «fallo de la API se muestra al usuario» del reto de ajedrez prepara un fallo simulado y termina sin comprobar el mensaje. Jest lo incluye entre los casos superados, pero ese resultado deja abierta la comprobación de qué ve el alumno cuando falla el servicio. Las pruebas con jsdom tampoco verifican el aspecto visual en un navegador real. [Caso de ajedrez](../../tests/daily-chess.test.js)

## Trazabilidad entre historias y pruebas

Respuesta a la RTF del Grupo 5 (observación 21). Para cada historia entregada se indica qué comprueba y qué pruebas lo cubren. La ejecución del 14/12 con HU27 y HU41 se recoge arriba. Es una selección: el archivo enlazado tiene más casos de la misma historia.

| HU | Qué se comprueba | Pruebas | Resultado |
|---|---|---|---|
| HU01 Asignaturas | Alta, edición y borrado; nombre único por usuario; aislamiento entre cuentas | [test_app.py](../../tests/test_app.py): `test_crear_asignatura_valida_y_recortar_espacios`, `test_el_nombre_es_unico_por_usuario_incluso_con_acentos_descompuestos`, `test_asignaturas_aisladas_entre_usuarios` | Pasa |
| HU04 Tareas, entregas y exámenes | Ciclo de los tres tipos; fechas de ayer, hoy y mañana; el examen exige asignatura | [test_app.py](../../tests/test_app.py): `test_hu04_ciclo_completo_de_los_tres_tipos`, `test_hu04_fechas_ayer_hoy_y_manana_en_alta_y_edicion`; [test_reparto_horas.py](../../tests/test_reparto_horas.py): `test_examen_exige_asignatura` | Pasa |
| HU05 Horario de clases | Horas válidas, sin solapes el mismo día; días no lectivos | [test_horarios.py](../../tests/test_horarios.py): `test_crear_clase_evita_solapamientos_mismo_dia`, `test_permite_clases_adyacentes_o_en_dias_distintos`, `test_crear_periodo_libre_rango_fechas` | Pasa |
| HU06 Generación del plan | Siete días sin solapes; respeta clases y días libres; reparto por objetivos y déficit | [test_planificador.py](../../tests/test_planificador.py): `test_siete_dias_con_fechas_y_horas`, `test_clases_bloquean_sesiones_y_se_reanuda_despues`; [test_reparto_horas.py](../../tests/test_reparto_horas.py): `test_falta_de_huecos_comunica_deficit` | Pasa |
| HU07 Calendario semanal | Pinta los siete días; conserva el plan al recargar | [plan.test.js](../../tests/plan.test.js): «pinta siete días y las sesiones…», «conserva y recupera el horario y parámetros tras refrescar» | Pasa |
| HU11 Descansos | El descanso aparece entre sesiones y no antes de un bloqueo | [plan.test.js](../../tests/plan.test.js): «muestra un descanso entre sesiones consecutivas…», «no muestra descanso entre sesiones si después de una hay un bloqueo» | Pasa |
| HU12 Dificultad y prioridad | Niveles válidos; valor por defecto; llegan al generador | [test_app.py](../../tests/test_app.py): `test_crear_asignatura_dificultad_por_defecto_es_media`, `test_hu12_datos_guardados_y_disponibles_para_generador_hu06`; [test_planificador.py](../../tests/test_planificador.py): `test_prioridad_alta_recibe_mas_tiempo` | Pasa |
| HU13 Horas deseadas | Objetivo semanal válido y respetado en el plan | [test_objetivos_semanales.py](../../tests/test_objetivos_semanales.py): `test_valores_invalidos_no_se_guardan`, `test_plan_respeta_objetivo_semanal_de_asignatura` | Pasa |
| HU16 Preferencias de estudio | Duración entre 15 y 240 min; la franja de concentración ordena los huecos | [test_preferencias_estudio.py](../../tests/test_preferencias_estudio.py): `test_put_rechaza_duracion_menor_a_15`, `test_franja_tarde_prioriza_huecos_de_tarde` | Pasa |
| HU19 Recordatorios | Margen configurable; sin duplicados ni datos ajenos; muestra la asignatura | [test_configuracion_recordatorios.py](../../tests/test_configuracion_recordatorios.py): `test_filtro_de_recordatorios_usa_la_preferencia`, `test_recordatorios_sin_duplicados_y_aislados`, `test_recordatorios_indican_la_asignatura_si_existe` | Pasa |
| HU20 Registro | Validaciones; correo único; se guarda el hash y no la contraseña | [test_app.py](../../tests/test_app.py): `test_registro_validaciones`, `test_registro_email_duplicado`, `test_registro_guarda_hash_y_no_password_original` | Pasa |
| HU21 Inicio de sesión | Acceso correcto e incorrecto; cierre de sesión; rutas protegidas | [test_app.py](../../tests/test_app.py): `test_login_exitoso_y_fallido`, `test_logout_limpia_sesion`, `test_proteccion_rutas_sin_autenticacion` | Pasa |
| HU23 Apartado por asignatura | Cada apartado muestra solo lo de su asignatura | [test_app.py](../../tests/test_app.py): `test_listado_y_apartados_individuales_no_mezclan_asignaturas` | Pasa |
| HU26 Temario | Alta, edición y borrado de temas; filtro de pendientes | [test_app.py](../../tests/test_app.py): `test_crear_tema_crea_bloque_vacio_con_titulo_normalizado`, `test_listar_temas_separa_asignaturas_y_filtra_pendientes` | Pasa |
| HU27 To-Dos (incluye HU28 y HU29) | Gestión, aislamiento, filtros de estado, búsqueda parcial, combinación y resultado vacío | [test_app.py](../../tests/test_app.py) y [app.test.js](../../tests/app.test.js), bloque «búsqueda por título de To-Dos» | Pasa |
| HU40 Modo claro y oscuro | Preferencia guardada frente a la del sistema | [theme.test.js](../../tests/theme.test.js): «la preferencia guardada prevalece sobre la del sistema» | Pasa |
| HU41 Panel de Inicio | Una, dos o cuatro columnas según el ancho, sin solapamientos | [test_dashboard_layout.py](../../tests/test_dashboard_layout.py) y Chromium 158 en claro y oscuro a 375, 430, 768, 1366 y 1920 px | Pasa |
| HU44 Retos de ajedrez | Cinco retos sin solución; respaldo local si falla la API | [test_chess_api.py](../../tests/test_chess_api.py): `test_daily_returns_five_without_answers`, `test_external_api_down_uses_five_local_puzzles` | Pasa |
| HU45 Sudoku | Reto diario determinista; se rechazan tableros inválidos | [test_mini_games.py](../../tests/test_mini_games.py): `test_sudoku_daily_is_deterministic`, `test_reject_invalid_board` | Pasa |
| HU46 2048 | Tablero de 16 celdas y movimientos | [mini-games.test.js](../../tests/mini-games.test.js): «2048 tiene 16 celdas y reinicio», «2048 responde a botones de movimiento» | Pasa |
| HU47 Simon | Cuatro colores y arranque | [mini-games.test.js](../../tests/mini-games.test.js): «Simon tiene cuatro colores y empieza» | Pasa |

HU02 (disponibilidad semanal) queda fuera de la tabla de funcionalidades entregadas porque permanece abierta y preparada para un desarrollo posterior. La aplicación permite configurar una franja horaria general y bloqueos puntuales, pero todavía no permite guardar franjas recurrentes diferentes para cada día de la semana.

## Reproducción

Desde la raíz de la revisión indicada, con un entorno virtual Python activo y Node.js 20 o posterior:

```sh
python -m pip install -r requirements-dev.txt
python -m coverage run --source=backend,app,planificador -m tests.run_tests
python -m coverage report -m
npm install --no-package-lock
npm run test:frontend
```

Para ejecutar el backend sin medir cobertura se utiliza `python tests/run_tests.py`. El 94 % corresponde a la medición del 8 de diciembre; los 219 casos de Python y 171 de Jest son de la comprobación de HU27 y HU41 del 14 de diciembre, sin nueva medición de cobertura. La versión etiquetada tendrá su propio registro en [Verificación de la release](Verificacion-de-la-release.md).
