# Reparto equilibrado y tareas

Esta referencia ya implementa el recorrido técnico. El reparto siguiente organiza **la comprensión, reproducción y defensa posterior**: no atribuye a Eddy o Carol tareas personales que aún no hayan hecho.

| Color | Responsable | Provincia | Rama |
|---|---|---|---|
| 🔵 Azul | Eddy Santana Batista | Málaga | `malaga` |
| 🔴 Rojo | Carol, cuenta GitHub `Leneda` | Sevilla | `sevilla` |
| 🟢 Verde | Responsable principal por tarea y revisión del otro | Común | integración en `main` |

## Cada participante hace de todo

Ocho bloques completos por provincia: fuentes; limpieza/validación/cartografía; EDA; flujos/dependencia; comparación temporal; app/exportación; ML/negocio; pruebas/documentación/defensa. Los detalles, archivos y criterios están en [tareas.json](tareas.json) y en las Issues del repositorio.

## Dificultad real

| Bloque | Dificultad | Motivo |
|---|---|---|
| Fuentes y unidades territoriales | Alta | Descargas nacionales, agrupaciones _AM, cronología y licencias |
| Limpieza y geografía | Alta | CRS, correspondencias y denominadores, sin inventar geometrías |
| EDA y resultados | Media | Requiere interpretar cobertura y extremos, no solo producir gráficos |
| Flujos y dependencia | Alta | Diferenciar volumen, proporciones, intrazonal y destinos externos |
| Comparativa de días | Media | Medias, bases cero, calendario y muestra pequeña |
| Streamlit | Media | Filtros coherentes, tablas, CSV y estados vacíos |
| Machine Learning | Alta | Variables, escalado, validación interna, estabilidad y límites |
| Tests y defensa | Media/alta | Probar casos límite y explicar decisiones con evidencias |

Málaga tiene 58 zonas y Sevilla 91, pero ambas usan el mismo motor. El número de municipios por sí solo no mide carga: leer, implementar y defender cada bloque pesa más que procesar unas filas más. La aportación previa de Carol cuenta como investigación/prototipo y su auditoría evita repetir errores, pero sus números simulados no se convierten en evidencia oficial.

El trabajo común se reparte en tres responsabilidades principales para cada uno: Eddy, arquitectura/identidad/copia; Carol, demo y accesibilidad/documentación/presentación. El otro revisa en cada caso. Revisar la carga después de las primeras dos tareas de cada provincia y mover un bloque común si existe desequilibrio real.

## Cómo trabajar sin esperar continuamente

1. Ambos clonan el repositorio completo en su ordenador; las ramas no son carpetas.
2. Acordar contrato de datos y componentes compartidos antes de modificar funciones comunes.
3. Tomar una tarea de la provincia y marcarla en curso, con archivos previstos.
4. Desarrollar y probar el bloque en `malaga` o `sevilla`.
5. Abrir una pull request pequeña; el compañero revisa cálculos, legibilidad y funcionamiento.
6. Integrar en `main` solo cuando pasen las pruebas. Actualizar ambas ramas antes de otra tarea.
7. Si ambos necesitan el mismo archivo compartido, acordar quién cambia esa función y el otro adelanta una tarea independiente.

No hay turnos exclusivos para trabajar: la coordinación se limita a componentes comunes e integración. No se crean historiales artificiales ni commits diarios programados.

## Jira y GitHub

La distribución de esta referencia queda en GitHub para que sea visible al profesor. Cada tarea tiene responsable, rama, objetivo, evidencia y criterio de aceptación. Estados sugeridos: pendiente → en curso → en revisión → terminada; «bloqueada» debe indicar causa y próxima acción.

El Jira de Carol conserva su planificación existente. No se ha modificado ni se afirma sincronización automática. `docs/tareas_jira.csv` facilita trasladar las tareas cuando ambos decidan qué tablero será el principal. No mantener dos estados manuales contradictorios: enlazar cada incidencia Jira con su Issue o PR de GitHub.

La tarea KAN-4, análisis del briefing, queda respondida por docs/requisitos.md, docs/fuentes.md y este reparto, pero todavía necesita revisión de ambos. KAN-3 no tenía descripción concreta en la lectura realizada, por lo que no se le inventa contenido.
