"""Aplicación conjunta. Ejecutar: streamlit run streamlit_app.py."""
import json
from pathlib import Path
import geopandas as gpd
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st

from config import PROCESSED, PROVINCES, ROOT
from commalaga.acquisition import sha256
from commalaga.analysis import capital_flows, compare_days, csv_bytes, hourly_profile, municipal_metrics, select_days
from commalaga.clustering import build_features, cluster_profiles, FEATURES
from commalaga.validation import validate_flows
from commalaga.visualization import flow_map, style_chart, PETROL, LIME, ORANGE
from ui import apply_identity, header

st.set_page_config(page_title="COMMALAGA | Movilidad Málaga–Sevilla", page_icon="assets/logo.svg", layout="wide")
apply_identity()


@st.cache_data(show_spinner="Comprobando la instantánea de datos…")
def load_snapshot(folder):
    folder = Path(folder)
    manifest = json.loads((folder / "manifest.json").read_text())
    # La demo siempre declara de dónde vienen los datos y verifica su integridad.
    for name, expected in manifest["outputs"].items():
        if sha256(folder / name) != expected:
            raise ValueError(f"El archivo {name} no coincide con su manifiesto. Reejecutar el pipeline.")
    flows = pd.read_csv(folder / "flows.csv.gz", dtype={"origin": str, "destination": str})
    return validate_flows(flows), gpd.read_file(folder / "zones.geojson"), manifest


def table_labels(frame):
    return frame.rename(columns={"zone_id": "Código zona", "name": "Zona", "province": "Provincia",
        "origin": "Origen", "destination": "Destino", "trips": "Viajes/día", "outbound": "Salidas/día",
        "inbound": "Entradas/día", "to_capital": "Hacia capital/día", "dependency_pct": "Dependencia (%)",
        "net_inbound": "Saldo entradas/día", "observed_days": "Días observados", "members": "Municipios incluidos",
        "to_capital_work": "Capital · laborable", "to_capital_holiday": "Capital · festivo/domingo",
        "change_pct": "Cambio (%)", "rank_work": "Puesto laborable", "rank_holiday": "Puesto festivo/domingo",
        "rank_change": "Mejora de posición", "cluster": "Grupo"})


with st.sidebar:
    st.image(str(ROOT / "assets/logo.svg"), width=210)
    st.caption("ANÁLISIS DE MOVILIDAD · DATOS ABIERTOS")
    province = st.selectbox("Provincia", list(PROVINCES), format_func=lambda key: PROVINCES[key]["name"])
    section = st.radio("Sección", ["Explorador", "Comparativa", "Machine Learning", "Fuentes y método", "Equipo y defensa"])
    day_type = st.selectbox("Tipo de día", ["Laborable", "Festivo / domingo"])
    top_n = st.slider("Top N de orígenes", min_value=1, max_value=25, value=10)
    threshold = st.slider("Dependencia mínima de la capital (%)", min_value=0, max_value=100, value=0, step=5)
    st.caption("Top N y umbral filtran el explorador. La comparativa y el ML estudian todas las zonas para evitar sesgos de selección.")
    st.divider()
    st.caption("Instantánea histórica · marzo de 2023. Funciona sin conexión después de instalar las dependencias.")
    st.markdown("[Repositorio y documentación](https://github.com/EddySantanaBootcamp3/COMMALAGA-SEVILLA)")

header(province)
try:
    flows, all_zones, manifest = load_snapshot(str(PROCESSED))
except (OSError, ValueError, KeyError) as error:
    st.error(f"No se puede abrir la instantánea: {error}")
    st.code("python app.py", language="bash")
    st.stop()

settings = PROVINCES[province]
capital = settings["capital"]
calendar = manifest["calendar"]
zones = all_zones[all_zones.province == settings["name"]].copy()
selected = select_days(flows, calendar, day_type)
metrics = municipal_metrics(selected, zones, capital)
names = zones.set_index("zone_id").name.to_dict()
comparison = compare_days(flows, zones, capital, calendar)
dates = sorted(selected.date.unique())
st.caption("FUENTE: TRANSPORTES · VIAJES ESTIMADOS PUBLICADOS, NO PERSONAS ÚNICAS. LÍMITES: IECA / DERA. "
           + "Fechas del filtro: " + ", ".join(dates))
st.html('<div id="explorador"></div>')

if section == "Explorador":
    st.subheader(f"Flujos hacia {settings['name']}")
    st.write("Identifica los corredores con más desplazamientos y las zonas con mayor dependencia de la capital.")
    candidates = metrics[(metrics.zone_id != capital) & (metrics.dependency_pct >= threshold)].copy()
    candidates = candidates.sort_values(["to_capital", "zone_id"], ascending=[False, True]).head(top_n)
    ranking = capital_flows(selected, capital)
    ranking = ranking[ranking.origin.isin(candidates.zone_id)]
    columns = st.columns(3)
    columns[0].metric("Viajes hacia la capital · selección/día", f"{candidates.to_capital.sum():,.1f}")
    columns[1].metric("Zonas en la selección", len(candidates))
    median = candidates.dependency_pct.median()
    columns[2].metric("Dependencia mediana · selección", "Sin datos" if pd.isna(median) else f"{median:.1f} %")
    if candidates.empty:
        st.info("No hay zonas para este umbral. Reduce la dependencia mínima para ampliar la selección.")
    left, right = st.columns([1.25, 1])
    with left:
        st.markdown("**01 · Conectividad territorial**")
        st.plotly_chart(flow_map(zones, ranking, capital), width="stretch", key="flow_map", config={"displaylogo": False})
        st.caption("Grosor proporcional a √viajes. Flechas: origen → capital. Líneas rectas entre puntos interiores de zonas; no son rutas ni transbordos. Mapa local sin teselas.")
    with right:
        st.markdown("**02 · Ranking de orígenes**")
        plot_data = candidates.sort_values("to_capital")
        figure = px.bar(plot_data, x="to_capital", y="name", orientation="h", labels={"to_capital": "Viajes medios/día", "name": "Zona"}, color_discrete_sequence=[PETROL])
        st.plotly_chart(style_chart(figure, 450), width="stretch", key="rank", config={"displaylogo": False})
    st.markdown("**03 · Candidatos a zona dormitorio**")
    st.write("El umbral es una regla descriptiva: viajes interzonales hacia la capital / todas las salidas interzonales publicadas. Una dependencia alta por sí sola no prueba un motivo laboral.")
    cards = st.columns(3)
    for index, row in enumerate(candidates.sort_values("dependency_pct", ascending=False).head(3).itertuples()):
        cards[index].metric(row.name, f"{row.dependency_pct:.1f} %", help="Porcentaje de salidas interzonales publicadas que termina en la capital. No demuestra el motivo laboral del viaje.")
    shown = candidates.merge(zones[["zone_id", "members"]], on="zone_id")
    st.dataframe(table_labels(shown), hide_index=True, width="stretch")
    st.download_button("Descargar selección CSV", csv_bytes(table_labels(shown)), f"{province}_seleccion.csv", "text/csv")
    st.markdown("**04 · Ritmo horario hacia la capital**")
    st.caption("Este gráfico representa todos los orígenes de la provincia, con independencia del Top N. Las 24 horas proceden del archivo original.")
    local_origins = selected[selected.origin.isin(zones.zone_id)]
    hours = hourly_profile(local_origins, capital)
    st.plotly_chart(style_chart(px.line(hours, x="hour", y="trips", markers=True, labels={"hour": "Hora de inicio", "trips": "Viajes medios/día"}, color_discrete_sequence=[PETROL])), width="stretch", key="hours")
    with st.expander("Consultar y descargar los flujos que forman el mapa"):
        detail = selected[(selected.origin.isin(candidates.zone_id)) & (selected.destination == capital)]
        st.dataframe(detail, hide_index=True, width="stretch")
        st.download_button("Descargar flujos horarios CSV", csv_bytes(detail), f"{province}_flujos_filtrados.csv", "text/csv")

elif section == "Comparativa":
    st.subheader("Laborables frente a festivos / domingos")
    st.write("Comparamos medias diarias de dos laborables y dos domingos. Esta muestra no permite separar estacionalidad ni generalizar a todos los festivos.")
    view = comparison[comparison.zone_id != capital].copy()
    left, right = st.columns(2)
    with left:
        fig = px.scatter(view, x="to_capital_work", y="to_capital_holiday", hover_name="name", color_discrete_sequence=[PETROL], labels={"to_capital_work": "Laborable · viajes/día", "to_capital_holiday": "Festivo/domingo · viajes/día"})
        limit = max(view.to_capital_work.max(), view.to_capital_holiday.max())
        fig.add_trace(go.Scatter(x=[0,limit], y=[0,limit], mode="lines", line=dict(color="#8B4F00", dash="dash"), name="Sin cambio"))
        st.plotly_chart(style_chart(fig), width="stretch", key="comparison")
    with right:
        chosen = st.selectbox("Zona para estudiar su evolución", list(view.zone_id), format_func=lambda code: names[code])
        daily = flows[(flows.origin == chosen) & (flows.destination == capital)].groupby("date").trips.sum().reindex(calendar.keys(), fill_value=0).rename_axis("date").reset_index()
        daily["Tipo"] = daily.date.map(calendar)
        st.plotly_chart(style_chart(px.bar(daily, x="date", y="trips", color="Tipo", color_discrete_sequence=[PETROL, "#8B4F00"], labels={"date": "Día observado", "trips": "Viajes/día"})), width="stretch", key="daily")
    cols = ["zone_id", "name", "to_capital_work", "to_capital_holiday", "change_pct", "rank_work", "rank_holiday", "rank_change"]
    out = table_labels(view[cols].sort_values("to_capital_work", ascending=False))
    st.dataframe(out, hide_index=True, width="stretch")
    st.caption("Cambio % = (media festiva − media laborable) / media laborable × 100. Si la base es cero, el cambio queda sin calcular. Un cambio de ranking no implica una causa.")
    st.download_button("Descargar comparación CSV", csv_bytes(out), f"{province}_comparativa.csv", "text/csv")

elif section == "Machine Learning":
    st.subheader("Perfiles de movilidad · segmentación exploratoria")
    st.write("Agrupa zonas con patrones parecidos para preparar estudios de servicio diferenciados. No predice demanda futura ni decide dónde invertir automáticamente.")
    features = build_features(comparison, capital)
    try:
        clusters, scores = cluster_profiles(features)
    except ValueError as error:
        st.info(str(error))
        st.stop()
    best = scores.iloc[0]
    cols = st.columns(3)
    cols[0].metric("Mejor candidato interno", f"{best.algorithm} · {int(best.k)} grupos")
    cols[1].metric("Silueta (−1 a 1)", f"{best.silhouette:.3f}")
    cols[2].metric("Zonas con datos completos", len(clusters))
    st.caption("Selección por mayor silueta entre KMeans y Ward, k=2…5, sobre variables estandarizadas. Es validación interna, no porcentaje de acierto.")
    plot = clusters.copy()
    plot["Grupo"] = plot.cluster.astype(str)
    fig = px.scatter(plot, x="dependency_pct", y="outbound_change_pct", color="Grupo", hover_name="name", color_discrete_sequence=[PETROL, "#8B4F00", "#183B6B", "#8B3E5B", "#356B1D"], labels={"dependency_pct": "Dependencia de capital (%)", "outbound_change_pct": "Cambio de salidas festivo/laborable (%)"})
    st.plotly_chart(style_chart(fig, 400), width="stretch", key="clusters")
    left, right = st.columns(2)
    with left:
        st.markdown("**Comparación de algoritmos**")
        st.dataframe(scores, hide_index=True, width="stretch")
    with right:
        km = scores[scores.algorithm == "KMeans"].sort_values("k")
        st.plotly_chart(style_chart(px.line(km, x="k", y="inertia", markers=True, labels={"k":"Número de grupos", "inertia":"Inercia (codo)"}, color_discrete_sequence=[PETROL])), width="stretch", key="elbow")
    st.markdown("**Qué distingue a cada grupo**")
    profiles = clusters.groupby("cluster")[FEATURES].median().round(3)
    st.dataframe(profiles, width="stretch")
    st.caption("Variables: dependencia, cambio de salidas, entradas/salidas y log(1 + salidas). ARI mide estabilidad ante semillas; no prueba utilidad externa. La muestra histórica y los agrupamientos _AM condicionan los perfiles.")
    st.dataframe(table_labels(clusters[["zone_id", "name", "cluster"]]), hide_index=True, width="stretch")
    st.download_button("Descargar segmentos CSV", csv_bytes(clusters), f"{province}_segmentos.csv", "text/csv")

elif section == "Fuentes y método":
    st.subheader("Datos trazables, decisiones explicables")
    st.write("Los viajes son estimaciones oficiales agregadas a partir de telefonía móvil. Una fila representa viajes, no personas únicas, pasajeros de autobús ni vehículos.")
    st.markdown("**Proceso:** descarga nacional → agregación de dimensiones → conservación de entradas y salidas de ambas provincias → validación → unión INE/zona MITMA → indicadores → gráficos y segmentación.")
    st.markdown("**Unidad territorial:** los códigos `_AM` son agrupaciones. Sus polígonos son la unión de municipios DERA. No se reparten los viajes entre municipios sin observación individual.")
    st.markdown("**Uso de negocio:** priorizar corredores para estudiar frecuencias y coordinar servicios. Para decidir inversiones hacen falta horarios, capacidad, modo de transporte, costes y validación con operadores.")
    st.info("La instantánea usa marzo de 2023 y cartografía descargada en diciembre de 2026. Es un análisis histórico ilustrativo; los límites actuales pueden diferir de los del periodo. No se mezclan series anteriores y posteriores al cambio metodológico de julio de 2025.")
    st.dataframe(zones[["zone_id", "name", "members", "municipality_count"]], hide_index=True, width="stretch")
    with st.expander("Manifiesto: fechas, archivos, procedencia y SHA-256"):
        st.json(manifest)
    dictionary = pd.read_csv(ROOT / "docs/diccionario_datos.csv")
    st.dataframe(dictionary, hide_index=True, width="stretch")
    st.markdown("[Fuentes, licencias y limitaciones](https://github.com/EddySantanaBootcamp3/COMMALAGA-SEVILLA/blob/main/docs/fuentes.md)")
    st.download_button("Descargar manifiesto JSON", json.dumps(manifest, ensure_ascii=False, indent=2), "manifest.json", "application/json")

else:
    st.subheader("Un proyecto conjunto, dos recorridos completos")
    st.markdown("🔵 **Eddy Santana Batista · Málaga · rama `malaga`**  \n🔴 **Carol (GitHub: Leneda) · Sevilla · rama `sevilla`**")
    st.write("Cada participante trabaja datos, limpieza, EDA, indicadores, visualización, Machine Learning, pruebas y documentación de su provincia. La infraestructura y el diseño son comunes y se revisan entre ambos.")
    st.info("Esta es una versión de referencia construida con asistencia de IA. El reparto describe responsabilidades para la copia de aprendizaje; no certifica que cada persona haya realizado ya esas tareas.")
    st.markdown("**Defensa · 30 minutos:** negocio y contexto compartido → 10 min Eddy → 10 min Carol → cierre y preguntas compartidos. Introducción, cierre y preguntas suman 10 min.")
    st.markdown("[Guion y enlaces al código](https://github.com/EddySantanaBootcamp3/COMMALAGA-SEVILLA/blob/main/presentacion/guion.md) · [Reparto y tareas](https://github.com/EddySantanaBootcamp3/COMMALAGA-SEVILLA/blob/main/docs/reparto.md) · [Uso de IA](https://github.com/EddySantanaBootcamp3/COMMALAGA-SEVILLA/blob/main/docs/uso_ia.md)")
    st.markdown("**Antes de la demo:** arrancar en local, cambiar provincia y tipo de día, abrir la comparativa y el ML, descargar un CSV. No hay descargas externas durante la exposición.")

st.html('<div id="metodo"></div>')
with st.expander("Nuestra metodología y límites"):
    st.write("Matrices oficiales agregadas por fecha, zona y hora. Medias sobre los días observados, dependencia con todos los destinos y cartografía agrupada mediante la relación INE–MITMA. Muestra histórica de cuatro días; sin inferencia causal ni predicción de demanda futura.")
    st.markdown("[Leer metodología completa](https://github.com/EddySantanaBootcamp3/COMMALAGA-SEVILLA/blob/main/docs/metodologia.md)")
st.html('<footer class="cm-foot">COMMALAGA · Movilidad Málaga–Sevilla<br>Eddy Santana Batista y Carol · Proyecto formativo · Datos abiertos, análisis reproducible.</footer>')
