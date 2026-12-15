# Sprint Retrospectives

Recopilación alineada con el [apartado 2.4 de la Memoria Final](Memoria%20Final.md#24-sprint-retrospectives). Las páginas de la wiki enlazadas conservan el registro de cada sprint.

## Sprint 1 - Diseño y Definición del Backlog. Historias de usuario.

[Wiki](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/wiki/Sprint-1)

**Análisis general sobre el flujo de trabajo empleado:** se empezó a trabajar con el método Scrum, intentando aplicar las técnicas relacionadas de este. Se escogieron una serie de tareas para realizar este Sprint y se fueron realizando a lo largo de las dos semanas. Se realizaron pequeños Daily Scrum entre clases o en el desplazamiento entre facultades y se comunicaron avances por un chat grupal.  
**Puntos que salieron bien:** la comunicación entre nosotros, al ser un grupo reducido, fue fácil y permitió saber qué se había avanzado.  
**Puntos que pueden mejorarse:** como se dijo en el Sprint review, al ser una nueva forma de trabajar, el flujo fue lento y a veces tedioso. Además, aunque se tenía en cuenta la duración del Sprint, se acabaron retrasando las tareas a la segunda mitad de este en lugar de un trabajo más repartido en el tiempo.  
**Cosas a recordar para futuros Sprints:** se debe gestionar mejor la realización de tareas en el tiempo del Sprint y tener en cuenta otros factores que pueden influenciarlo.

## Sprint 2 — Selección de tecnologías y diseño inicial

[Wiki](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/wiki/Sprint-2)

**Puntos que salieron bien**  
-Puesta en marcha y superación del arranque: A pesar de las dudas y dificultades iniciales sobre cómo organizar el trabajo en equipo, se logró romper la inercia inicial y poner en marcha el proyecto.  
-Adquisición de conocimientos básicos: El equipo comenzó a adquirir aprendizaje sobre nuevos lenguajes de programación y sobre la metodología de organización y documentación de sprints.   
-Conexión de componentes: Se logró completar la integración funcional entre las capas de front-end y back-end.  

**Problemas encontrados**  
-Dificultades con la Inteligencia Artificial: Hubo falta de experiencia previa trabajando con herramientas de IA, lo que derivó en problemas para entender y controlar el código generado por estas.   
-Cálculo de tiempos erróneo: Faltó criterio para juzgar el tiempo real que requería cada historia de usuario, derivando en una sobreestimación de la capacidad de trabajo que tenía el equipo.   
-Deficiencias en la coordinación: La falta de coordinación y comunicación fluida entre los miembros del equipo dificultó el avance conjunto.   

**A tener en cuenta para futuros Sprints**  
-Ajuste de la planificación: Evitar la sobreambición y ajustar las estimaciones a la capacidad real del equipo en cada sprint.  
-Cohesión de grupo: Fomentar el trabajo en equipo y mejorar la comunicación continua entre los integrantes.   
-Dominio técnico e IA: Incrementar la familiarización con los nuevos lenguajes de programación y mejorar la comprensión crítica del código generado por IA antes de integrarlo.

## Sprint 3 — Pruebas unitarias y nuevas funcionalidades

[Wiki](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/wiki/Sprint-3)

**Puntos que salieron bien**  
La coordinación entre los miembros del equipo fue mejor a la hora de trabajar en el proyecto y, sobre todo, la estimación de tiempo sobre las tareas mejoró, haciendo que no quedasen historias de usuario sin hacer o terminar a diferencia del anterior Sprint. En relación a lo último, se tuvo más en cuenta la gestión de riesgos para elegir un Sprint backlog reducido tomando como un factor los exámenes que teníamos.  
También mejoró nuestro modo de trabajo con asistencia de la IA en comparación al Sprint pasado gracias a la adición de comentarios que hicieron mejor nuestro entendimiento del código ya presente y el que se llegase a generar.

**Problemas encontrados**  
Aunque se mejoró el uso de la IA como fue dicho, aún es necesario familiarizarse más con las tecnologías que estamos utilizando para tener código de mejor calidad y trabajar de manera más fluida.  
Además, la incorporación de las pruebas unitarias a mitad del Sprint, aunque llegaron a completarse por la menor carga elegida en el Sprint backlog, fue algo que no teníamos en cuenta como un riesgo. El desarrollo del código usando el TDD y estas pruebas unitarias también disrumpió un poco nuestro flujo de trabajo e hizo que se tuviera que adaptar a ello.  

**A tener en cuenta para futuros Sprints**  
 - El desarrollo fue lento al principio del Sprint, por lo que debería de mejorarse la distribución para futuro.  
 - Como fue dicho anteriormente, se debe mejorar nuestro manejo del código y las tecnologías utilizadas.
 - Se debe de seguir utilizando el TDD para la implementación de las futuras funcionalidades de la aplicación web.

## Sprint 4 — Gestión académica por asignatura, tareas, recordatorios y planificación horaria

[Wiki](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/wiki/Sprint-4)

**Puntos que salieron bien**
- **Consolidación del núcleo académico y del horario:** Se completó con éxito todo el bloque funcional asociado a las asignaturas individuales (temario, tareas con entregas, recordatorios, dificultad y prioridad) junto con la creación del horario de clases, dotando a la aplicación de una base sólida para la organización semanal.
- **Mayor madurez técnica y calidad del código:** A diferencia de sprints anteriores, el equipo integró migraciones seguras en SQLite, validaciones robustas en el backend y una batería de pruebas unitarias para respaldar cada nueva funcionalidad.
- **Uso más efectivo de herramientas de apoyo:** Se mejoró la capacidad para guiar y revisar el código generado con asistencia de IA, integrándolo de forma más limpia en la arquitectura existente.

**Problemas encontrados**
- **Dependencia entre bloques funcionales:** El módulo de calendario semanal requería tener cerrada previamente la estructura del horario de clases, lo que retrasó su arranque frente al resto de historias.

**A tener en cuenta para futuros Sprints**
- **Definir responsables claros desde el Sprint Planning:** Asignar desde el primer día paquetes de trabajo desacoplados con hitos intermedios a mitad de sprint para detectar retrasos a tiempo y lograr completar el 100 % del Sprint Backlog.
- **Priorizar el calendario semanal y el motor de planificación:** Centrar los esfuerzos del próximo sprint en completar el calendario semanal (HU07) y las dependencias necesarias para el generador automático de planes de estudio (HU06).

## Sprint 5

[Wiki](https://github.com/Qpalmer45/IS1-Planificador-de-Estudios/wiki/Sprint-5)

**Puntos que salieron bien**  
Al tener ya la experiencia de anteriores Sprints, en este se pudieron desarrollar bastantes más historias de usuario sin excederse con la planificación inicial ni acabar dejando alguna pendiente. Además, se aplicó correctamente el "commit extensive" en que nos propusimos mejorar en el anterior Sprint, haciendo commits y push al repositorio remoto de forma más frecuente tras cada adición funcional.  
Además, se ha mejorado también en el uso de la documentación tanto en la wiki como en el docs del código y la comunicación dentro del equipo sobre los avance que ha hecho cada uno.  
Finalmente, se han intentado resolver ya los problemas con las historias de usuario que llevábamos arrastrando, lo que hizo que se trabajase con menor confusión o incertidumbre sobre  las HU.

**Problemas encontrados**  
Se han producido problemas sobre todo con las RTF (tanto las redactadas como las recibidas). En su mayoría se han debido a la inexperiencia con ellas, haciendo que no se tuviese una idea clara de cómo debían hacerse o escribirse. Además, la comunicación con otros grupos y encuadre de horarios para hacer las reuniones y actas resultó complicada.

**A tener en cuenta para futuros Sprints**  
Acercándonos ya al final del proyecto, nos queda pulir completamente nuestra metodología de trabajo y revisar que todo lo que tenemos está hecho de manera correcta con ayuda de las RTFs que nos hicieron los demás grupos.

## Cómo evolucionó nuestra forma de trabajar

Si leemos las retrospectivas seguidas, se repiten los mismos temas. Algunos los fuimos corrigiendo y otros no:

| Tema | Al principio | Al final |
|---|---|---|
| Estimar la capacidad | En el Sprint 2 nos comprometimos a más de lo que podíamos hacer | Desde el Sprint 3 elegimos backlogs a nuestra medida y en el Sprint 5 no quedó nada pendiente |
| Coordinación | En el Sprint 2 faltó comunicación entre nosotros | En el Sprint 4 propusimos asignar responsables desde el planning y en el Sprint 5 cada uno contaba mejor lo que había hecho |
| Uso de la IA | En el Sprint 2 no entendíamos bien el código que generaba | Comentamos el código en el Sprint 3 y en el Sprint 4 ya sabíamos guiarla y revisar lo que generaba |
| Prácticas técnicas | Sin pruebas ni costumbre de subir cambios a menudo | Pruebas desde el Sprint 3 y commits pequeños y frecuentes en el Sprint 5 |
| Reparto del tiempo | En el Sprint 1 dejamos el trabajo para la segunda semana | En el Sprint 3 seguimos arrancando lento y en el Sprint 4 HU07 se quedó fuera |

Lo que mejor funcionó fue ajustar el backlog a lo que realmente podíamos hacer: es la razón de que pasáramos de dejar historias a medias a terminarlas todas. También ganamos soltura con las herramientas, tanto técnicas como la IA.

Lo que no conseguimos resolver del todo fue el reparto del trabajo a lo largo del sprint: casi siempre arrancábamos despacio y acumulábamos tareas al final. Tampoco llegamos a aplicar la revisión del código por otro compañero que pedía nuestra Definition of Done. Y las RTF del Sprint 5 nos costaron más de lo esperado, tanto hacerlas como coordinarnos con los otros grupos.

## Sprint Final

> Balance retrospectivo del **último sprint del proyecto**, basado en el seguimiento documentado. No consta un acta separada de la reunión.

**Puntos que salieron bien**  
Las RTF nos ayudaron a convertir observaciones generales en comprobaciones concretas. En HU27 verificamos cómo se combinan la búsqueda y el estado; en HU41 comprobamos un ancho en el que el problema se podía reproducir. Enlazar esos casos con el backlog y la memoria hizo más fácil explicar por qué se dio por terminado cada cambio.

**Problemas encontrados**  
Algunas fichas y documentos quedaron desactualizados mientras cambiaba la aplicación. Eso obligó a volver sobre el catálogo y los anexos durante el cierre. Tampoco todos los cambios pasaron por una revisión de otra persona: la integración de G5-08 quedó registrada como excepción, con sus pruebas. Los resultados de una revisión anterior no acreditan por sí solos la versión que se entregará.

**Conclusión del proyecto**  
Terminamos con una forma más clara de acreditar lo que habíamos hecho: cada corrección importante debía tener un criterio comprobable, una prueba y un commit de referencia. La revisión por otra persona fue la parte que menos consolidamos. Al cerrar el proyecto dejamos distinguidas las comprobaciones realizadas, las pendientes y las excepciones registradas.
