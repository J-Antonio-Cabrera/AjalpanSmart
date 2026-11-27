
import requests
import streamlit as st
import pandas as pd
import plotly.express as px
import base64

from datetime import datetime

from modules.weather import (
    get_location,
    get_weather,
    describe_weather
)

from modules.air_quality import (
    get_air_quality,
    classify_aqi
)


# ==========================================
# CONFIGURACION GENERAL
# ==========================================

st.set_page_config(
    page_title="Ajalpan Smart",
    page_icon="🌎",
    layout="wide"
)


# ==========================================
# CARGAR IMAGEN DE FONDO
# ==========================================

with open("assets/ajalpan.jpg", "rb") as imagen:
    imagen_base64 = base64.b64encode(
        imagen.read()
    ).decode()


# ==========================================
# DISEÑO VISUAL
# ==========================================

css = """
<style>

/* ==========================================
   FONDO GENERAL CON FOTOGRAFIA
========================================== */

.stApp {
    background-image:
        linear-gradient(
            rgba(238, 246, 249, 0.86),
            rgba(238, 246, 249, 0.86)
        ),
        url("data:image/jpeg;base64,IMAGEN_BASE64");

    background-size: cover;
    background-position: center center;
    background-repeat: no-repeat;
    background-attachment: fixed;
}

/* ==========================================
   CONTENIDO PRINCIPAL
========================================== */

.block-container {
    padding-top: 2.5rem;
    padding-bottom: 3rem;
    max-width: 1450px;
}

/* ==========================================
   ENCABEZADOS
========================================== */

h1, h2, h3, h4 {
    color: #123B50 !important;
    font-weight: 750 !important;
}

.subtitle {
    color: #52717D !important;
    font-size: 1.1rem;
}

/* ==========================================
   BARRA SUPERIOR
========================================== */

[data-testid="stHeader"] {
    background: rgba(238, 246, 249, 0.92) !important;
}

/* ==========================================
   MENU LATERAL
========================================== */

[data-testid="stSidebar"] {
    background: linear-gradient(
        180deg,
        #123B50 0%,
        #155B65 100%
    ) !important;

    border-right: 2px solid #13A89E;
    box-shadow: 4px 0 18px rgba(18, 59, 80, 0.18);
}

[data-testid="stSidebar"] > div:first-child {
    background: transparent !important;
}

/* TEXTOS DEL MENU */

[data-testid="stSidebar"] [data-testid="stMarkdownContainer"],
[data-testid="stSidebar"] [data-testid="stSidebarNav"] span,
[data-testid="stSidebar"] [data-testid="stSidebarNav"] a,
[data-testid="stSidebar"] [data-testid="stSidebarNav"] a * {
    color: #FFFFFF !important;
}

/* OPCIONES DEL MENU */

[data-testid="stSidebar"] [data-testid="stSidebarNav"] a {
    border-radius: 10px;
    margin: 5px 0;
    border: 1px solid transparent;
    transition: all 0.2s ease;
}

/* EFECTO AL PASAR EL CURSOR */

[data-testid="stSidebar"] [data-testid="stSidebarNav"] a:hover {
    background: rgba(19, 168, 158, 0.25) !important;
    border: 1px solid #13A89E;
}

/* PAGINA ACTIVA */

[data-testid="stSidebar"] [data-testid="stSidebarNav"] a[aria-current="page"] {
    background: #13A89E !important;
    border: 1px solid #54D6C8;
    border-radius: 10px;
    font-weight: 750 !important;
}

[data-testid="stSidebar"] [data-testid="stSidebarNav"] a[aria-current="page"] * {
    color: #FFFFFF !important;
}

/* ICONOS */

[data-testid="stSidebar"] [data-testid="stSidebarNav"] svg {
    color: #A9E4DC !important;
}

/* ==========================================
   TARJETAS DE METRICAS
========================================== */

[data-testid="stMetric"] {
    background-color: rgba(255, 255, 255, 0.94);
    padding: 20px;
    border-radius: 15px;
    border: 1px solid #D8EAE7;
    box-shadow: 0 4px 12px rgba(18, 59, 80, 0.09);
}

[data-testid="stMetricValue"] {
    color: #123B50 !important;
    font-weight: 750 !important;
}

[data-testid="stMetricLabel"] {
    color: #52717D !important;
    font-weight: 650 !important;
}

/* ==========================================
   BOTONES
========================================== */

.stButton > button,
.stDownloadButton > button {
    background: linear-gradient(
        90deg,
        #123B50,
        #13A89E
    ) !important;

    color: #FFFFFF !important;
    border: none !important;
    border-radius: 10px !important;
    padding: 0.6rem 1.2rem;
    font-weight: 650;
    transition: all 0.2s ease;
}

.stButton > button:hover,
.stDownloadButton > button:hover {
    background: #0D7775 !important;
    color: #FFFFFF !important;
    border: none !important;
}

/* ==========================================
   CONTENEDORES
========================================== */

[data-testid="stVerticalBlockBorderWrapper"] {
    background-color: rgba(255, 255, 255, 0.94);
    border-radius: 12px;
    border: 1px solid #D8EAE7;
}

/* ==========================================
   EXPANDERS
========================================== */

[data-testid="stExpander"] {
    background-color: rgba(255, 255, 255, 0.94);
    border-radius: 12px;
    border: 1px solid #D8EAE7;
}

/* ==========================================
   TABLAS
========================================== */

[data-testid="stDataFrame"] {
    background-color: rgba(255, 255, 255, 0.96);
    border-radius: 12px;
}

/* ==========================================
   MENSAJES
========================================== */

[data-testid="stAlert"] {
    background-color: rgba(255, 255, 255, 0.94);
    border-radius: 12px;
}

/* ==========================================
   DIVISORES
========================================== */

hr {
    border-color: #D3E4E5;
}

</style>
"""

css = css.replace(
    "IMAGEN_BASE64",
    imagen_base64
)

st.markdown(
    css,
    unsafe_allow_html=True
)


# ==========================================
# ENCABEZADO
# ==========================================

st.title("🌎 AJALPAN SMART")

st.markdown(
    "### Centro de Información Inteligente"
)

st.markdown(
    '<p class="subtitle">'
    'Monitoreo meteorológico y ambiental de Ajalpan, Puebla'
    '</p>',
    unsafe_allow_html=True
)

st.divider()


# ==========================================
# ACTUALIZACION DE INFORMACION
# ==========================================

if st.button("🔄 Actualizar información"):

    st.cache_data.clear()
    st.rerun()


# ==========================================
# FUNCIONES DE CONSULTA
# ==========================================

@st.cache_data(ttl=1800)
def load_location():
    return get_location()


@st.cache_data(ttl=1800)
def load_weather(latitude, longitude):
    return get_weather(latitude, longitude)


@st.cache_data(ttl=1800)
def load_air_quality(latitude, longitude):
    return get_air_quality(latitude, longitude)


def format_value(value, units=None):

    if value is None:
        return "N/D"

    try:
        value = float(value)
        unit = (units or "").strip()

        return f"{value:.1f} {unit}".strip()

    except (ValueError, TypeError):
        return "N/D"


# ==========================================
# CONSULTA PRINCIPAL
# ==========================================

try:

    with st.spinner(
        "Consultando información meteorológica..."
    ):

        location = load_location()

        latitude = location["latitude"]
        longitude = location["longitude"]

        weather = load_weather(
            latitude,
            longitude
        )

    current = weather["current"]
    daily = weather["daily"]


    # ======================================
    # UBICACION
    # ======================================

    st.success(
        f"📍 {location['name']}, "
        f"{location.get('admin1', 'Puebla')}, "
        f"{location.get('country', 'México')}"
    )

    st.caption(
        "Última consulta: "
        f"{datetime.now().strftime('%d/%m/%Y %H:%M:%S')}"
    )


    # ======================================
    # CLIMA ACTUAL
    # ======================================

    st.subheader(
        "🌤️ Condiciones meteorológicas actuales"
    )

    condition = describe_weather(
        current["weather_code"]
    )

    st.markdown(
        f"### {condition}"
    )

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "🌡️ Temperatura",
        f"{current['temperature_2m']} °C"
    )

    col2.metric(
        "🤗 Sensación térmica",
        f"{current['apparent_temperature']} °C"
    )

    col3.metric(
        "💧 Humedad",
        f"{current['relative_humidity_2m']} %"
    )

    col4, col5, col6 = st.columns(3)

    col4.metric(
        "💨 Velocidad del viento",
        f"{current['wind_speed_10m']} km/h"
    )

    col5.metric(
        "🌧️ Precipitación",
        f"{current['precipitation']} mm"
    )

    col6.metric(
        "☀️ Luz solar",
        "Día" if current["is_day"] else "Noche"
    )


    # ======================================
    # CALIDAD DEL AIRE
    # ======================================

    st.divider()

    st.subheader(
        "🌫️ Monitoreo de la calidad del aire"
    )

    try:

        with st.spinner(
            "Consultando calidad del aire..."
        ):

            air = load_air_quality(
                latitude,
                longitude
            )

        air_current = air["current"]

        air_units = air.get(
            "current_units",
            {}
        )

        aqi = air_current.get(
            "european_aqi"
        )

        classification = classify_aqi(aqi)


        # ==================================
        # INDICE EUROPEO AQI
        # ==================================

        st.markdown(
            "#### Índice europeo de calidad del aire"
        )

        aqi_col1, aqi_col2 = st.columns(2)

        with aqi_col1:

            with st.container(border=True):

                st.markdown(
                    "🌍 European AQI"
                )

                st.title(
                    format_value(aqi)
                )

        with aqi_col2:

            with st.container(border=True):

                st.markdown(
                    "Estado de calidad del aire"
                )

                st.subheader(
                    classification
                )


        # ==================================
        # RECOMENDACIONES AMBIENTALES
        # ==================================

        recommendations = {

            "Buena": (
                "La calidad del aire es favorable. "
                "Se pueden realizar actividades habituales al aire libre."
            ),

            "Razonablemente buena": (
                "Las condiciones son generalmente favorables. "
                "Continúa atento a los cambios ambientales."
            ),

            "Moderada": (
                "Conviene prestar atención a la calidad del aire, "
                "especialmente si eres sensible a la contaminación."
            ),

            "Mala": (
                "Se recomienda reducir actividades físicas intensas "
                "al aire libre y prestar atención a posibles molestias."
            ),

            "Muy mala": (
                "Se recomienda limitar la exposición al aire libre, "
                "especialmente para personas sensibles."
            ),

            "Extremadamente mala": (
                "Se recomienda evitar la exposición prolongada "
                "al aire libre y consultar avisos oficiales."
            ),

            "Sin informacion": (
                "No hay información suficiente para evaluar "
                "la calidad del aire."
            )
        }

        recommendation = recommendations.get(
            classification,
            "No hay una recomendación disponible."
        )

        st.markdown(
            "#### Recomendación ambiental"
        )

        if classification in [
            "Buena",
            "Razonablemente buena"
        ]:

            st.success(recommendation)

        elif classification == "Moderada":

            st.info(recommendation)

        else:

            st.warning(recommendation)


        # ==================================
        # CONTAMINANTES
        # ==================================

        st.markdown(
            "#### Indicadores de contaminantes"
        )

        pollutants = [

            ("PM2.5", "pm2_5"),

            ("PM10", "pm10"),

            ("Monóxido de carbono (CO)", "carbon_monoxide"),

            ("Dióxido de nitrógeno (NO₂)", "nitrogen_dioxide"),

            ("Dióxido de azufre (SO₂)", "sulphur_dioxide"),

            ("Ozono (O₃)", "ozone")

        ]

        for start in range(0, len(pollutants), 3):

            columns = st.columns(3)

            for column, (label, key) in zip(
                columns,
                pollutants[start:start + 3]
            ):

                column.metric(
                    label,
                    format_value(
                        air_current.get(key),
                        air_units.get(key, "")
                    )
                )


        # ==================================
        # DATOS TECNICOS DE CALIDAD DEL AIRE
        # ==================================

        with st.expander(
            "🔍 Consultar datos técnicos de calidad del aire"
        ):

            st.json(air_current)

        st.caption(
            "Fuente: Open-Meteo Air Quality. "
            "Los datos son estimaciones de modelos atmosféricos "
            "y no necesariamente mediciones de una estación local."
        )


    except requests.exceptions.RequestException as error:

        st.warning(
            f"No fue posible consultar la calidad del aire: {error}"
        )

    except (ValueError, KeyError, TypeError) as error:

        st.warning(
            f"No se pudo procesar la información ambiental: {error}"
        )


    # ======================================
    # PRONOSTICO DE SIETE DIAS
    # ======================================

    st.divider()

    st.subheader(
        "📅 Pronóstico de los próximos 7 días"
    )

    forecast = pd.DataFrame({

        "Fecha": pd.to_datetime(
            daily["time"]
        ),

        "Temperatura máxima": daily[
            "temperature_2m_max"
        ],

        "Temperatura mínima": daily[
            "temperature_2m_min"
        ],

        "Probabilidad de lluvia": daily[
            "precipitation_probability_max"
        ]

    })

    forecast["Condición"] = [
        describe_weather(code)
        for code in daily["weather_code"]
    ]

    st.dataframe(
        forecast,
        use_container_width=True,
        hide_index=True
    )


    # ======================================
    # GRAFICA DE TEMPERATURAS
    # ======================================

    st.subheader(
        "📊 Análisis de temperaturas"
    )

    chart = px.line(
        forecast,
        x="Fecha",
        y=[
            "Temperatura máxima",
            "Temperatura mínima"
        ],
        markers=True,
        title="Temperaturas previstas en Ajalpan",
        labels={
            "value": "Temperatura (°C)",
            "Fecha": "Fecha",
            "variable": "Indicador"
        },
        color_discrete_sequence=[
            "#13A89E",
            "#123B50"
        ]
    )

    chart.update_layout(
        plot_bgcolor="white",
        paper_bgcolor="white",
        font_color="#123B50",
        title_font_color="#123B50"
    )

    st.plotly_chart(
        chart,
        use_container_width=True
    )


    # ======================================
    # DATOS TECNICOS DEL CLIMA
    # ======================================

    with st.expander(
        "🔍 Consultar datos técnicos del clima"
    ):

        st.write(
            "Latitud:",
            latitude
        )

        st.write(
            "Longitud:",
            longitude
        )

        st.write(
            "Zona horaria:",
            weather["timezone"]
        )

        st.json(current)


    # ======================================
    # FUENTES DE INFORMACION
    # ======================================

    st.divider()

    st.caption(
        "Fuentes: Open-Meteo Weather Forecast "
        "y Open-Meteo Air Quality."
    )

    st.caption(
        "AJALPAN SMART | Centro de Información Inteligente"
    )


except requests.exceptions.RequestException as error:

    st.error(
        f"No fue posible conectar con Open-Meteo: {error}"
    )


except (ValueError, KeyError, TypeError) as error:

    st.error(
        f"Se produjo un problema al procesar los datos: {error}"
    )
