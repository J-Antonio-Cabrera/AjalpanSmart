
import streamlit as st
import pandas as pd
import plotly.express as px
import requests

from modules.weather import get_location

from modules.air_quality import (
    get_air_quality,
    classify_aqi
)

from modules.design import apply_design


# ==========================================
# CONFIGURACIÓN DE LA PÁGINA
# ==========================================

st.set_page_config(
    page_title="Calidad del Aire | Ajalpan Smart",
    page_icon="🌿",
    layout="wide"
)

# Aplicar diseño general de Ajalpan Smart
apply_design()


# ==========================================
# ENCABEZADO
# ==========================================

st.title("🌿 Calidad del Aire")

st.markdown(
    "Consulta los principales indicadores de calidad "
    "del aire en Ajalpan, Puebla."
)

st.divider()


# ==========================================
# FUNCIONES PARA CONSULTAR LOS DATOS
# ==========================================

@st.cache_data(ttl=1800)
def load_location():
    return get_location()


@st.cache_data(ttl=1800)
def load_air_quality(latitude, longitude):
    return get_air_quality(latitude, longitude)


# ==========================================
# ACTUALIZAR INFORMACIÓN
# ==========================================

if st.button("🔄 Actualizar datos"):

    st.cache_data.clear()
    st.rerun()


# ==========================================
# CONSULTA PRINCIPAL
# ==========================================

try:

    with st.spinner(
        "Consultando indicadores ambientales..."
    ):

        location = load_location()

        latitude = location["latitude"]
        longitude = location["longitude"]

        data = load_air_quality(
            latitude,
            longitude
        )

    current = data.get("current", {})
    hourly = data.get("hourly", {})


    # ======================================
    # UBICACIÓN
    # ======================================

    st.success(
        f"📍 {location['name']}, "
        f"{location.get('admin1', 'Puebla')}, México"
    )


    # ======================================
    # ÍNDICE DE CALIDAD DEL AIRE
    # ======================================

    st.header("🌎 Índice de calidad del aire")

    aqi = current.get("european_aqi")

    if aqi is not None:

        category = classify_aqi(aqi)

        col1, col2 = st.columns(2)

        with col1:

            with st.container(border=True):

                st.metric(
                    "🌍 Índice europeo AQI",
                    f"{aqi}"
                )

        with col2:

            with st.container(border=True):

                st.metric(
                    "Clasificación",
                    category
                )


        # RECOMENDACIÓN SEGÚN EL ÍNDICE

        if aqi <= 20:

            st.success(
                "El indicador modelado se encuentra "
                "en una categoría favorable."
            )

        elif aqi <= 40:

            st.info(
                "La calidad del aire se encuentra "
                "en una categoría razonablemente buena."
            )

        elif aqi <= 60:

            st.warning(
                "El indicador modelado se encuentra "
                "en una categoría moderada."
            )

        else:

            st.error(
                "El indicador modelado muestra una "
                "categoría desfavorable."
            )

    else:

        st.info(
            "No hay un valor AQI disponible."
        )


    st.divider()


    # ======================================
    # INDICADORES DE CONTAMINANTES
    # ======================================

    st.header("🧪 Indicadores de contaminantes")

    pollutants = [

        ("PM2.5", "pm2_5", "µg/m³"),

        ("PM10", "pm10", "µg/m³"),

        ("Ozono (O₃)", "ozone", "µg/m³"),

        ("Dióxido de nitrógeno (NO₂)", "nitrogen_dioxide", "µg/m³"),

        ("Dióxido de azufre (SO₂)", "sulphur_dioxide", "µg/m³"),

        ("Monóxido de carbono (CO)", "carbon_monoxide", "µg/m³")

    ]

    for start in range(0, len(pollutants), 3):

        columns = st.columns(3)

        for column, (label, key, unit) in zip(
            columns,
            pollutants[start:start + 3]
        ):

            value = current.get(key)

            with column:

                if value is not None:

                    st.metric(
                        label,
                        f"{value:.2f} {unit}"
                    )

                else:

                    st.metric(
                        label,
                        "Sin datos"
                    )


    st.divider()


    # ======================================
    # EVOLUCIÓN DE LA CALIDAD DEL AIRE
    # ======================================

    st.header("📊 Evolución de la calidad del aire")

    if hourly.get("time"):

        chart_data = pd.DataFrame({

            "Hora": pd.to_datetime(
                hourly["time"]
            ),

            "PM2.5": hourly.get(
                "pm2_5",
                []
            ),

            "PM10": hourly.get(
                "pm10",
                []
            ),

            "AQI europeo": hourly.get(
                "european_aqi",
                []
            )

        })

        selected_variable = st.selectbox(
            "Selecciona un indicador:",
            [
                "PM2.5",
                "PM10",
                "AQI europeo"
            ]
        )

        chart = px.line(

            chart_data,

            x="Hora",

            y=selected_variable,

            markers=True,

            title=f"Evolución de {selected_variable}",

            labels={
                "Hora": "Hora",
                selected_variable: "Valor"
            },

            color_discrete_sequence=[
                "#13A89E"
            ]

        )

        chart.update_layout(

            xaxis_title="Hora",

            yaxis_title="Valor",

            hovermode="x unified",

            plot_bgcolor="white",

            paper_bgcolor="white",

            font_color="#123B50",

            title_font_color="#123B50"

        )

        st.plotly_chart(
            chart,
            use_container_width=True
        )


        # ==================================
        # DESCARGAR INFORMACIÓN
        # ==================================

        st.download_button(

            "📥 Descargar datos ambientales CSV",

            data=chart_data.to_csv(
                index=False
            ).encode("utf-8-sig"),

            file_name="ajalpan_calidad_aire.csv",

            mime="text/csv"

        )

    else:

        st.warning(
            "No hay datos horarios disponibles."
        )


    st.divider()


    # ======================================
    # INFORMACIÓN DEL SERVICIO
    # ======================================

    st.header("ℹ️ Información del servicio")

    with st.container(border=True):

        st.markdown("""
        **Fuente:** Open-Meteo Air Quality API.

        **Modelo:** CAMS.

        **Resolución espacial aproximada:**
        - 11 km para el modelo europeo.
        - 45 km para el modelo global.

        **Nota:** Los resultados son estimaciones del modelo
        y no mediciones directas de una estación local.
        """)


    # ======================================
    # DATOS TÉCNICOS
    # ======================================

    with st.expander(
        "🔍 Consultar datos técnicos de calidad del aire"
    ):

        st.write("**Latitud:**", latitude)

        st.write("**Longitud:**", longitude)

        st.json(current)


    # ======================================
    # FUENTES DE INFORMACIÓN
    # ======================================

    st.divider()

    st.caption(
        "Datos ambientales: Open-Meteo Air Quality API (CC BY 4.0)."
    )

    st.caption(
        "AJALPAN SMART | Centro de Información Inteligente"
    )


except requests.exceptions.RequestException as error:

    st.error(
        f"Error al consultar la API: {error}"
    )


except (ValueError, KeyError, TypeError) as error:

    st.error(
        f"Error al procesar la información: {error}"
    )


except Exception as error:

    st.error(
        "Se produjo un problema inesperado."
    )

    with st.expander("Consultar detalles del error"):

        st.code(str(error))


# ==========================================
# BOTÓN DE ACTUALIZACIÓN FINAL
# ==========================================

st.divider()

if st.button("🔄 Actualizar información ambiental"):

    st.cache_data.clear()
    st.rerun()
