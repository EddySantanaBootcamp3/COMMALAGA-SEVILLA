# COMMALAGA · Movilidad Málaga–Sevilla

<img src="assets/logo.svg" alt="COMMALAGA" width="260">

**Eddy Santana Batista y Carol (GitHub: Leneda).** Aplicación Streamlit y pipeline Python para estudiar flujos hacia ambas capitales, comparar días y explorar perfiles de movilidad.

## Abrir la aplicación

Python 3.11 o 3.12. Desde la raíz del repositorio:

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
python -m pip install -e ".[dev]"
streamlit run streamlit_app.py
```

En Windows también se puede ejecutar [ABRIR-WINDOWS.bat](ABRIR-WINDOWS.bat). La primera instalación necesita Internet. La instantánea incluida permite explorar las dos provincias, entrenar la segmentación y descargar CSV sin consultar servicios externos durante la demo.

## Qué entrega esta referencia

| Entregable | Dónde está |
|---|---|
| Aplicación interactiva | [streamlit_app.py](streamlit_app.py) |
| Descarga y preparación de datos | [app.py](app.py), [acquisition.py](src/commalaga/acquisition.py), [config.py](config.py) |
| Datos reales y manifiesto SHA-256 | [data/processed](data/processed) |
| EDA y segmentación ejecutados | [notebooks](notebooks), [informes](informes) |
| Pruebas y cobertura | [tests](tests), [informe de validación](informes/validacion.md) |
| Manual de usuario | [docs/manual_usuario.md](docs/manual_usuario.md) |
| Diseño y atribuciones | [docs/manual_diseno.md](docs/manual_diseno.md), [assets/ATRIBUCIONES.md](assets/ATRIBUCIONES.md) |
| Requisitos y aceptación | [docs/requisitos.md](docs/requisitos.md) |
| Reparto equilibrado | [docs/reparto.md](docs/reparto.md), [tareas](https://github.com/EddySantanaBootcamp3/COMMALAGA-SEVILLA/issues) |
| Presentación y defensa | [presentacion](presentacion) |
| Cómo rehacer el trabajo en otra copia | [docs/copia_aprendizaje.md](docs/copia_aprendizaje.md) |

## Alcance y resultados

Se incluyen **471.893 filas horarias agregadas**, correspondientes a cuatro fechas de marzo de 2023: 1 y 2 (laborables), 5 y 12 (domingos). La cartografía cubre **209 municipios, agrupados en 149 zonas MITMA**: 58 de Málaga y 91 de Sevilla. Las fuentes y sus hashes figuran en el manifiesto.

Los datos de viajes son **estimaciones oficiales publicadas**, no datos simulados ni un recuento de personas únicas. Las zonas `_AM` agrupan municipios: se conserva esa unidad territorial. Se mantienen los viajes a destinos externos a las provincias para no inflar la dependencia de las capitales. [Método y límites](docs/metodologia.md).

El proyecto responde al briefing **Análisis de Movilidad — Sevilla & Málaga**, con Transportes y DERA. Andalucía Quick Data, SIMA, una web separada o una aplicación móvil no son entregables obligatorios de este briefing.

## Organización de GitHub

| Rama | Responsabilidad prevista |
|---|---|
| `main` | Referencia conjunta integrada y comprobada |
| `malaga` | Recorrido completo de Málaga, Eddy |
| `sevilla` | Recorrido completo de Sevilla, Carol |

Las ramas parten de la misma referencia. No se asigna falsamente autoría individual a código producido con asistencia de IA. Las tareas abiertas describen el trabajo de comprensión y reproducción en la futura copia; no significan que la referencia esté sin implementar. [Uso de IA](docs/uso_ia.md).

## Reproducir datos y pruebas

```bash
python app.py                 # Descarga y agrega los archivos nacionales
python app.py --offline       # Reprocesa descargas ya guardadas en data/raw
python scripts/generar_informes.py
pytest --cov=commalaga --cov-report=term-missing --cov-report=json:informes/cobertura.json
```

La primera reconstrucción descarga unos **476 MB comprimidos** y necesita espacio temporal adicional. No se suben archivos nacionales, cachés ni `.venv`. La app usa una instantánea pequeña versionada. No hay automatización de commits diarios.

## Copia en el ordenador de Eddy

Destino autorizado: `C:\Users\PC\Documents\COMMALAGA-SEVILLA`. [scripts/instalar_en_windows.ps1](scripts/instalar_en_windows.ps1) descarga el repositorio en esa ruta y se detiene si ya contiene archivos. Este entorno no ha escrito directamente en el disco C: ni ha probado el instalador en Windows.

Comprobación de GitHub Actions aprobada: [pruebas de la versión revisada](https://github.com/EddySantanaBootcamp3/COMMALAGA-SEVILLA/actions/runs/50157139367). El detalle del alcance y las limitaciones está en el informe de validación.

## Antes de entregar

Leer [la auditoría](informes/validacion.md) y ensayar la demo. La entrega indicada es el **27 de enero de 2027**; la presentación dispone de 30 minutos. Esta referencia es material de trabajo revisable, no una acreditación de contribuciones personales ni una certificación legal WCAG. Ninguna conclusión permite por sí sola recomendar una inversión en transporte.
