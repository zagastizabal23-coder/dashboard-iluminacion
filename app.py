import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="Dashboard de Iluminación", layout="wide")

habitaciones = {"Hab1": 75, "Hab2": 60, "Hab3": 0}
usuarios_activos = 5
consumo_total = 42.5
prom_diario = 1.6

historial = {
    "Día": ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"],
    "Consumo (kWh)": [4, 5, 4.5, 6, 6.5, 7, 8]
}

usuarios = {"Usuario1": 20, "Usuario2": 15, "Usuario3": 25, "Usuario4": 18, "Usuario5": 22}

st.title("📊 Dashboard de Iluminación Inteligente")

col1, col2, col3, col4 = st.columns(4)
col1.metric("Habitaciones", len(habitaciones))
col2.metric("Usuarios Activos", usuarios_activos)
col3.metric("Consumo Total (kWh)", consumo_total)
col4.metric("Promedio Diario (kWh)", prom_diario)

st.markdown("---")

left_col, right_col = st.columns([1, 2])

with left_col:
    st.subheader("Habitaciones")
    for hab, nivel in habitaciones.items():
        st.write(f"**{hab}** — {nivel}%")

    st.subheader("Niveles de Iluminación")
    for hab, nivel in habitaciones.items():
        st.progress(nivel / 100)

with right_col:
    st.subheader("Historial de Consumo")
    df_hist = pd.DataFrame(historial)
    fig1 = px.line(df_hist, x="Día", y="Consumo (kWh)")
    st.plotly_chart(fig1, use_container_width=True)

    st.subheader("Distribución por Usuario")
    df_users = pd.DataFrame({
        "Usuario": list(usuarios.keys()),
        "Consumo": list(usuarios.values())
    })
    fig2 = px.pie(df_users, names="Usuario", values="Consumo")
    st.plotly_chart(fig2, use_container_width=True)

st.markdown("---")
st.info("Modifica manualmente los valores en app.py para actualizar el dashboard.")
