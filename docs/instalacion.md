# Instalación y reproducción

Usar Python 3.11 o 3.12 de 64 bits. Clonar el repositorio, crear `.venv` y ejecutar `python -m pip install -e ".[dev]"`. Las dependencias principales se fijan en pyproject.toml a las versiones comprobadas para conservar los resultados; requirements.txt apunta a ese proyecto. El archivo `informes/entorno.txt` registra las versiones realmente comprobadas.

## Ejecución

- `streamlit run streamlit_app.py`: app sobre la instantánea versionada.
- `python app.py`: descarga fuentes y construye instantánea. Cambiar fechas en config.py antes de ejecutarlo.
- `python app.py --offline`: reconstruye con archivos nacionales ya descargados.
- `python scripts/generar_informes.py`: métricas, resultados ML y resumen automático.
- `python scripts/generar_notebooks.py`: notebooks con celdas reproducibles para cada provincia.
- `pytest --cov=commalaga --cov-report=term-missing`: pruebas sin llamadas de red reales.

La descarga inicial son aproximadamente 476 MB comprimidos. Reservar al menos 3 GB libres para fuentes, caché temporal y entorno; más si se amplían fechas. La agregación usa DuckDB con dos hilos y límite de memoria de 1 GB. El tiempo depende de disco y red.

La caché de descargas dura 24 h. Si la fuente falla y hay una copia previa, el manifiesto marca `cache_stale`. Con `--offline` no se intenta acceder a la red. No confundir la caché de descargas con la instantánea estable que la app lee.

## Despliegue opcional

En un servicio que soporte Streamlit, seleccionar repositorio y `streamlit_app.py`, Python 3.11/3.12 e instalar requirements.txt. La instantánea ya está incluida; no ejecutar el pipeline nacional en cada visita. No se necesitan secretos ni cuentas de API. Confirmar las condiciones del proveedor y su capacidad antes de publicar.

## Reproducibilidad

Conservar los hashes SHA-256 del manifiesto. Los límites DERA y la relación territorial son recursos actualizables: una futura descarga puede cambiar las salidas. Para reproducir exactamente esta referencia, usar la instantánea y las versiones registradas, o restaurar los archivos originales que coincidan con los hashes; no se promete que una descarga futura sea idéntica.
