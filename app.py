
import streamlit as st
from equipment_templates import BRANDS, METRICS_CATALOG, TEMPLATES

st.set_page_config(page_title="Ecopol SmartFarm", layout="wide")
st.title("Ecopol SmartFarm – Demo Mixto")

brand = st.selectbox("Marca", BRANDS)
template = TEMPLATES[brand]

st.subheader("Categorías")
st.write(template["categories"])

st.subheader("Métricas sugeridas")
st.write(template["metrics"])

st.subheader("Checklist mantenimiento")
for item in template["checklist"]:
    st.checkbox(item)
