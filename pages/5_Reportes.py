
import streamlit as st
import pandas as pd
import plotly.express as px

from modules.weather import get_location, get_weather
from modules.air_quality import get_air_quality
from modules.design import apply_design


# ==========================================
# CONFIGURACIÓN GENERAL
# ==========================================

st.set_page_config(
    page_title="Reportes - Ajalpan Smart",
    page_icon="📊",
    layout="wide"
)

apply_design()


# ==========================================
# ENCABEZADO
# ==========================================

st.title("📊 Centro de reportes")

st.markdown("""
Consulta, analiza y descarga información meteorológica
y de calidad del aire de Ajalpan, Puebla.
""")

st.divider()


# ==========================================
# FUNCIONES PARA CONSULTAR INFORMACIÓN
# ==========================================

@st.cache_data(ttl=1800)
def load_report_data():

    location = get_location()

    latitude = location["latitude"]
    longitude = location["longitude"]

    weather = get_weather(latitude, longitude)
    air = get_air_quality(latitude, longitude)

    return location, weather, air


# ==========================================
# CONSULTAR INFORMACIÓN
# ==========================================

try:

    with st.spinner("Obteniendo información para el reporte..."):

        location, weather, air = load_report_data()

    current = weather["current"]
    daily = weather["daily"]
    current_air = air["current"]

    st.success("Información consultada correctamente.")


    # ==========================================
    # INFORMACIÓN GENERAL
    # ==========================================

    st.subheader("📍 Información de ubicación")

    col1, col2, col3 = st.columns(3)

    with col1:
        with st.container(border=True):
            st.metric(
                "Localidad",
                location.get("name", "Ajalpan")
            )

    with col2:
        with st.container(border=True):
            st.metric(
                "Latitud",
                round(location["latitude"], 5)
            )

    with col3:
        with st.container(border=True):
            st.metric(
                "Longitud",
                round(location["longitude"], 5)
            )


    st.divider()


    # ==========================================
    # RESUMEN METEOROLÓGICO
    # ==========================================

    st.subheader("🌤️ Resumen meteorológico")

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        with st.container(border=True):
            st.metric(
                "Temperatura",
                f'{current["temperature_2m"]} °C'
            )

    with col2:
        with st.container(border=True):
            st.metric(
                "Sensación térmica",
                f'{current["apparent_temperature"]} °C'
            )

    with col3:
        with st.container(border=True):
            st.metric(
                "Humedad",
                f'{current["relative_humidity_2m"]} %'
            )

    with col4:
        with st.container(border=True):
            st.metric(
                "Viento",
                f'{current["wind_speed_10m"]} km/h'
            )


    # ==========================================
    # RESUMEN DE CALIDAD DEL AIRE
    # ==========================================

    st.divider()

    st.subheader("🌫️ Resumen de calidad del aire")

    col1, col2, col3 = st.columns(3)

    with col1:
        with st.container(border=True):
            st.metric(
                "Índice europeo AQI",
                current_air.get("european_aqi", "N/D")
            )

    with col2:
        with st.container(border=True):
            st.metric(
                "PM2.5",
                f'{current_air.get("pm2_5", "N/D")} μg/m³'
            )

    with col3:
        with st.container(border=True):
            st.metric(
                "PM10",
                f'{current_air.get("pm10", "N/D")} μg/m³'
            )


    # ==========================================
    # DATAFRAME METEOROLÓGICO
    # ==========================================

    df = pd.DataFrame({

        "Fecha": daily["time"],

        "Temperatura máxima (°C)":
            daily["temperature_2m_max"],

        "Temperatura mínima (°C)":
            daily["temperature_2m_min"],

        "Probabilidad de precipitación (%)":
            daily["precipitation_probability_max"]

    })


    st.divider()


    # ==========================================
    # GRÁFICA DE TEMPERATURAS
    # ==========================================

    st.subheader("📈 Comportamiento de la temperatura")

    df_grafica = df.melt(
        id_vars="Fecha",

        value_vars=[
            "Temperatura máxima (°C)",
            "Temperatura mínima (°C)"
        ],

        var_name="Tipo de temperatura",

        value_name="Temperatura"
    )

    figura = px.line(
        df_grafica,

        x="Fecha",

        y="Temperatura",

        color="Tipo de temperatura",

        markers=True,

        title="Pronóstico de temperatura para los próximos días",

        color_discrete_sequence=[
            "#123B50",
            "#13A89E"
        ]
    )

    figura.update_layout(
        plot_bgcolor="rgba(0,0,0,0)",
        paper_bgcolor="rgba(0,0,0,0)",
        font=dict(color="#123B50"),
        legend_title_text="Temperatura",
        margin=dict(l=20, r=20, t=60, b=20)
    )

    st.plotly_chart(
        figura,
        use_container_width=True
    )


    # ==========================================
    # TABLA DE DATOS METEOROLÓGICOS
    # ==========================================

    st.subheader("📋 Tabla de datos meteorológicos")

    st.dataframe(
        df,
        use_container_width=True,
        hide_index=True
    )


    # ==========================================
    # DESCARGAR REPORTE
    # ==========================================

    st.divider()

    st.subheader("📥 Descargar reporte")

    csv = df.to_csv(
        index=False
    ).encode("utf-8-sig")

    st.download_button(
        label="📥 Descargar reporte meteorológico CSV",

        data=csv,

        file_name="reporte_ajalpan.csv",

        mime="text/csv",

        use_container_width=True
    )


    # ==========================================
    # INFORMACIÓN TÉCNICA
    # ==========================================

    with st.expander("🔍 Consultar información técnica del reporte"):

        st.write("**Localidad:**", location.get("name", "Ajalpan"))

        st.write("**Estado:** Puebla")

        st.write("**País:** México")

        st.write("**Fuente meteorológica:** Open-Meteo")

        st.write("**Fuente de calidad del aire:** Open-Meteo Air Quality")

        st.write("**Tiempo de almacenamiento en caché:** 30 minutos")

        st.write(
            "Los datos meteorológicos y de calidad del aire "
            "son estimaciones de modelos y no necesariamente "
            "mediciones directas de una estación local."
        )


    # ==========================================
    # PIE DE PÁGINA
    # ==========================================

    st.divider()

    st.caption(
        "AJALPAN SMART | Centro de Información Inteligente"
    )

    st.caption(
        "Fuentes: Open-Meteo y Open-Meteo Air Quality API."
    )


# ==========================================
# MANEJO DE ERRORES
# ==========================================

except Exception as error:

    st.error(
        "No fue posible generar el reporte."
    )

    with st.expander("Ver detalles del error"):

        st.exception(error)

    st.info(
        "Comprueba tu conexión a Internet y que las APIs "
        "de clima y calidad del aire estén disponibles."
    )


# ==========================================
# ACTUALIZAR INFORMACIÓN
# ==========================================

if st.button("🔄 Actualizar información del reporte"):

    load_report_data.clear()

    st.rerun()
