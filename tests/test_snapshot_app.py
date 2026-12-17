"""Integración sobre datos reales incluidos y recorrido de las secciones Streamlit."""
import json
import geopandas as gpd
import pandas as pd
from streamlit.testing.v1 import AppTest
from config import ROOT, PROCESSED
from commalaga.acquisition import sha256
from commalaga.validation import validate_flows

def test_real_snapshot_integrity_and_geography():
    m=json.loads((PROCESSED/'manifest.json').read_text())
    for name,digest in m['outputs'].items():assert sha256(PROCESSED/name)==digest
    f=validate_flows(pd.read_csv(PROCESSED/'flows.csv.gz',dtype={'origin':str,'destination':str}))
    z=gpd.read_file(PROCESSED/'zones.geojson')
    assert len(f)==m['rows'] and f.date.nunique()==4
    assert z.zone_id.is_unique and z.geometry.is_valid.all()
    assert z.municipality_count.sum()==209 and m['unmapped_flow_zones']==[]
    assert {'29067','41091'}.issubset(z.zone_id)

def test_both_provinces_filters_and_all_sections():
    app=AppTest.from_file(str(ROOT/'streamlit_app.py'),default_timeout=60).run()
    assert not app.exception
    app.sidebar.selectbox[0].select('sevilla').run()
    app.sidebar.selectbox[1].select('Festivo / domingo').run()
    app.sidebar.slider[1].set_value(100).run()
    assert not app.exception
    for section in ['Comparativa','Machine Learning','Fuentes y método','Equipo y defensa']:
        app.sidebar.radio[0].set_value(section).run()
        assert not app.exception, section
