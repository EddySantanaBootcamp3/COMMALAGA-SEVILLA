# Auditoría de la referencia

Comprobación del 17 de diciembre de 2026. Entorno: Python 3.12.16, Linux.

## Resultado comprobado

- 25 tests aprobados. Cobertura de sentencias del núcleo: **98,86 %** (261 de 264 sentencias). Umbral configurado: 85 %.
- Casos cubiertos: denominadores con destinos externos, exclusión intrazonal, base cero, tipos, fechas, duplicados, agregación de dimensiones, caché/descarga fallida, agrupación _AM, mapa, segmentación y manifiesto.
- AppTest recorrió ambas provincias, el tipo de día y el umbral extremo, y todas las secciones sin excepciones.
- Dos notebooks ejecutados con siete celdas de código y tres figuras por provincia. Se ejecutaron con IPython dentro del proceso, sin servidor Jupyter ni puertos, guardando salidas reales.
- 471.893 filas agregadas y cuatro fechas. 209 municipios en 149 zonas MITMA. Sin municipios sin correspondencia ni zonas locales de flujo sin cartografía.
- SHA-256 de ambos archivos de la instantánea comprobados. Las fuentes y sus hashes figuran en el manifiesto.
- PDF de distribución de tres páginas renderizado e inspeccionado. Logotipo corregido tras detectar un problema de dimensiones SVG, conservando el trazado.
- Colores textuales principales calculados con fórmula WCAG. El lima no se usa como texto normal sobre blanco.

La cobertura se limita a src/commalaga. No cubre por sí sola el CSS, todas las interacciones del navegador, scripts auxiliares ni conformidad WCAG. El informe conserva una advertencia de deprecación del plugin anyio/pytest del entorno, sin fallo de pruebas.

## Compatibilidad y ejecución remota

La primera ejecución de GitHub Actions encontró una llamada privada `_append` en una prueba, incompatible con Pandas 3. Se sustituyó por `pd.concat` y se fijaron las versiones principales comprobadas, también para reproducir los resultados ML. El historial conserva esa corrección. La validación remota final se enlaza en informes/ci_github.json.

Ejecución remota aprobada: https://github.com/EddySantanaBootcamp3/COMMALAGA-SEVILLA/actions/runs/50157139367 sobre el commit `9e32148515727be38f8610209497b9f4ce0b4226`.

## Restricciones materiales

1. Cuatro fechas históricas no permiten estimar la movilidad actual ni generalizar a otros festivos o estaciones.
2. Cartografía y relaciones territoriales descargadas en 2026, sin réplica histórica DERA de 2023.
3. ML con siluetas moderadas, sin validación externa. ARI entre semillas no es estabilidad temporal.
4. El navegador remoto rechazó la conexión al servidor local; no se ha verificado allí la apariencia completa, zoom, teclado o lector de pantalla. Debe ensayarse en el ordenador real antes de entregar.
5. No se ha ejecutado la app ni el instalador en Windows. El acceso a C:\Users\PC\Documents\COMMALAGA-SEVILLA no está conectado a este entorno; no se afirma haber guardado archivos allí.
6. Carol todavía debe revisar la referencia. Su repositorio original no se modificó y Replit no se pudo abrir.
7. No se ha publicado una app externa. La presentación HTML y la app se abren desde la copia local.

## Cómo repetir

`pytest --cov=commalaga --cov-report=term-missing`

`python scripts/generar_informes.py`

`python scripts/generar_notebooks.py`

`python scripts/generar_plan_pdf.py`

No se considera lista una defensa sin que ambos participantes entiendan los supuestos, comprueben el diseño en pantalla y ensayen los cambios entre presentación, app y código.
