# Defensa del proyecto — 30 minutos

Abrir presentacion/presentacion.html desde la copia local. Navegar con flechas o botones. El archivo funciona sin conexión para las diapositivas. Los enlaces a código requieren conexión; mantener también el código local abierto como alternativa.

| Tiempo | Responsable | Contenido |
|---|---|---|
| 0–4 min | Ambos | Problema de negocio, usuarios, preguntas, cobertura y límites |
| 4–14 min | Eddy | Málaga: fuente, limpieza/EDA, resultado, demo y fragmento de código |
| 14–24 min | Carol | Sevilla: mismo recorrido y segmentación ML, demo y código |
| 24–26 min | Ambos | Validaciones, utilidad, límites y mejoras |
| 26–30 min | Ambos | Preguntas y cierre |

Introducción, cierre y preguntas suman 10 minutos. Cada participante dispone de 10 minutos propios. La narrativa sigue negocio → proceso → código dentro de cada parte, evitando repetir el marco común.

## Demostración en directo

1. Antes de empezar: arrancar app local, confirmar que carga ambas provincias y abrir estos documentos.
2. En la presentación, abrir el enlace a localhost:8501 o cambiar a la pestaña de la app.
3. Eddy: Málaga, laborable, Top 5, umbral 40 %. Mostrar mapa, porcentajes y descarga CSV. Pasar a Comparativa y explicar la zona en cabeza.
4. Carol: Sevilla, cambiar a domingo y enseñar el cambio de ranking. Abrir ML y justificar variables, escalado y selección.
5. Volver a la diapositiva de código. Abrir los enlaces permanentes de enlaces_codigo.md. Mostrar dónde se conserva _AM y cómo se calcula el denominador.
6. Si falla GitHub o Internet: enseñar los mismos archivos en el editor local. La app no descarga datos ni teselas durante la exposición.
7. Si la app falla: reiniciar y enseñar notebooks ejecutados y tablas. Ensayar este caso, no presentarlo como una demo en vivo si solo se muestran capturas.

## Fragmentos que conviene explicar

- acquisition.aggregate_raw: suma dimensiones y conserva destinos externos.
- acquisition.prepare_geography: código INE, zona _AM y disolución.
- analysis.municipal_metrics: medias diarias y dependencia con base explícita.
- analysis.compare_days: bases cero y comparación con medias.
- clustering.cluster_profiles: estandarización, candidatos y validación interna.
- tests/test_analysis.py: contraejemplo que detecta una dependencia inflada.

## Preguntas probables

**¿Son personas?** No, son viajes estimados publicados. Una persona puede hacer varios.

**¿Por qué hay menos zonas que municipios?** La fuente agrupa municipios; conservamos su unidad y disolvemos DERA mediante relación oficial.

**¿Por qué llamáis dormitorio?** Es una regla de dependencia ajustable. No demuestra residencia ni empleo de los viajeros.

**¿Por qué esos días?** Son una muestra histórica acotada y reproducible de dos laborables y dos domingos. No prueba estacionalidad.

**¿Por qué ML?** Explora patrones multivariantes para formular estudios diferenciados. No sustituye a los indicadores ni recomienda inversión automáticamente.

**¿Cómo entrenasteis y validasteis?** Ajuste de StandardScaler y clusters, comparación interna de silueta, codo, Davies–Bouldin y ARI. Falta validación temporal/externa para uso operativo.

**¿Qué hizo la IA?** Asistió la referencia de código y documentación. Las fuentes, cálculos, tests y resultados tienen evidencias. No entrenamos un modelo de lenguaje.

**¿Cómo repartisteis el trabajo?** Por provincia con el mismo recorrido completo, componentes comunes y revisión mutua. La referencia no acredita tareas personales aún no reproducidas.

**¿Qué cobertura tienen los tests?** Ver informes/validacion.md. La cobertura se refiere al núcleo Python, no a todas las interacciones visuales o al cumplimiento WCAG.

**¿Qué decisión de negocio permite?** Priorizar un corredor o perfil para contrastar capacidad, horarios, modos y costes. No afirmar ahorros o emisiones sin medirlos.
