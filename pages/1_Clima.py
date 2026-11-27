
import streamlit as st
import pandas as pd
import plotly.express as px

from modules.weather import (
    get_location,
    get_weather,
    describe_weather
)

from modules.design import apply_design


# ----------------------------------------
# CONFIGURACIÓN DE LA PÁGINA
# ----------------------------------------

st.set_page_config(
    page_title="Clima de Ajalpan",
    page_icon="🌤️",
    layout="wide"
)

# Aplicar diseño general de Ajalpan Smart
apply_design()


# ----------------------------------------
# FUNCIONES PARA CONSULTAR LOS DATOS
# ----------------------------------------

@st.cache_data(ttl=1800)
def load_location():
    return get_location()


@st.cache_data(ttl=1800)
def load_weather(latitude, longitude):
    return get_weather(latitude, longitude)


# ----------------------------------------
# ENCABEZADO
# ----------------------------------------

st.title("🌤️ Clima de Ajalpan")

st.markdown(
    "Consulta las condiciones meteorológicas actuales "
    "y el pronóstico de los próximos siete días."
)

st.divider()


# ----------------------------------------
# CONSULTA DE INFORMACIÓN
# ----------------------------------------

try:

    with st.spinner("Consultando información meteorológica..."):

        location = load_location()

        latitude = location["latitude"]
        longitude = location["longitude"]

        weather = load_weather(
            latitude,
            longitude
        )

    current = weather["current"]
    daily = weather["daily"]


    # ------------------------------------
    # UBICACIÓN
    # ------------------------------------

    st.success(
        f"Ubicación: {location['name']}, "
        f"{location.get('admin1', 'Puebla')}, "
        f"{location.get('country', 'México')}"
    )


    # ------------------------------------
    # CLIMA ACTUAL
    # ------------------------------------

    st.header("🌡️ Condiciones actuales")

    temperature = current["temperature_2m"]
    humidity = current["relative_humidity_2m"]
    apparent = current["apparent_temperature"]
    wind = current["wind_speed_10m"]
    precipitation = current["precipitation"]
    weather_code = current["weather_code"]
    is_day = current["is_day"]

    description = describe_weather(weather_code)

    if is_day:
        moment = "☀️ Día"
    else:
        moment = "🌙 Noche"


    # MÉTRICAS PRINCIPALES

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric(
            "🌡️ Temperatura",
            f"{temperature} °C"
        )

    with col2:
        st.metric(
            "🤔 Sensación térmica",
            f"{apparent} °C"
        )

    with col3:
        st.metric(
            "💧 Humedad relativa",
            f"{humidity} %"
        )


    # SEGUNDA FILA DE MÉTRICAS

    col4, col5, col6 = st.columns(3)

    with col4:
        st.metric(
            "💨 Velocidad del viento",
            f"{wind} km/h"
        )

    with col5:
        st.metric(
            "🌧️ Precipitación",
            f"{precipitation} mm"
        )

    with col6:
        st.metric(
            "🌤️ Condición del cielo",
            description
        )

    st.info(f"Momento del día: {moment}")

    st.caption(
        f"Última actualización reportada por la API: "
        f"{current.get('time', 'No disponible')}"
    )

    st.divider()


    # ------------------------------------
    # PRONÓSTICO DE SIETE DÍAS
    # ------------------------------------

    st.header("📅 Pronóstico de los próximos 7 días")

    forecast = pd.DataFrame({

        "Fecha": daily["time"],

        "Condición": [
            describe_weather(code)
            for code in daily["weather_code"]
        ],

        "Temperatura máxima (°C)": daily[
            "temperature_2m_max"
        ],

        "Temperatura mínima (°C)": daily[
            "temperature_2m_min"
        ],

        "Probabilidad de lluvia (%)": daily[
            "precipitation_probability_max"
        ],

        "Amanecer": daily["sunrise"],

        "Atardecer": daily["sunset"]

    })

    forecast["Fecha"] = pd.to_datetime(
        forecast["Fecha"]
    ).dt.strftime("%d/%m/%Y")

    st.dataframe(
        forecast,
        use_container_width=True,
        hide_index=True
    )

    st.divider()


    # ------------------------------------
    # GRÁFICA DE TEMPERATURAS
    # ------------------------------------

    st.header("📊 Temperaturas máximas y mínimas")

    temperature_data = pd.DataFrame({

        "Fecha": daily["time"],

        "Temperatura máxima": daily[
            "temperature_2m_max"
        ],

        "Temperatura mínima": daily[
            "temperature_2m_min"
        ]

    })

    temperature_data["Fecha"] = pd.to_datetime(
        temperature_data["Fecha"]
    )

    temperature_data = temperature_data.melt(
        id_vars="Fecha",
        value_vars=[
            "Temperatura máxima",
            "Temperatura mínima"
        ],
        var_name="Tipo de temperatura",
        value_name="Temperatura (°C)"
    )

    figure = px.line(
        temperature_data,
        x="Fecha",
        y="Temperatura (°C)",
        color="Tipo de temperatura",
        markers=True,
        title="Pronóstico de temperaturas para Ajalpan",
        color_discrete_sequence=[
            "#13A89E",
            "#123B50"
        ]
    )

    figure.update_layout(
        xaxis_title="Fecha",
        yaxis_title="Temperatura (°C)",
        hovermode="x unified",
        legend_title="Temperatura",
        plot_bgcolor="white",
        paper_bgcolor="white",
        font_color="#123B50"
    )

    st.plotly_chart(
        figure,
        use_container_width=True
    )

    st.divider()


    # ------------------------------------
    # PROBABILIDAD DE LLUVIA
    # ------------------------------------

    st.header("🌧️ Probabilidad de lluvia")

    rain_data = pd.DataFrame({

        "Fecha": daily["time"],

        "Probabilidad (%)": daily[
            "precipitation_probability_max"
        ]

    })

    rain_data["Fecha"] = pd.to_datetime(
        rain_data["Fecha"]
    )

    rain_figure = px.bar(
        rain_data,
        x="Fecha",
        y="Probabilidad (%)",
        title="Probabilidad máxima de lluvia por día",
        text="Probabilidad (%)",
        color_discrete_sequence=["#13A89E"]
    )

    rain_figure.update_layout(
        xaxis_title="Fecha",
        yaxis_title="Probabilidad (%)",
        yaxis_range=[0, 100],
        plot_bgcolor="white",
        paper_bgcolor="white",
        font_color="#123B50"
    )

    st.plotly_chart(
        rain_figure,
        use_container_width=True
    )

    st.divider()


    # ------------------------------------
    # DATOS TÉCNICOS
    # ------------------------------------

    with st.expander(
        "📍 Información técnica de la ubicación"
    ):

        st.write(
            f"**Localidad:** {location['name']}"
        )

        st.write(
            f"**Estado:** {location.get('admin1', 'No disponible')}"
        )

        st.write(
            f"**País:** {location.get('country', 'No disponible')}"
        )

        st.write(
            f"**Latitud:** {latitude}"
        )

        st.write(
            f"**Longitud:** {longitude}"
        )

        st.write(
            f"**Zona horaria:** {weather.get('timezone', 'No disponible')}"
        )

    st.caption(
        "Fuente: Open-Meteo. La información meteorológica "
        "se obtiene mediante modelos de pronóstico y puede "
        "diferir de las condiciones observadas en una estación local."
    )


except Exception as error:

    st.error(
        "No fue posible obtener la información meteorológica."
    )

    st.warning(
        "Verifica tu conexión a Internet e intenta nuevamente."
    )

    with st.expander("Ver detalles del error"):
        st.code(str(error))


# ----------------------------------------
# ACTUALIZAR INFORMACIÓN
# ----------------------------------------

st.divider()

if st.button("🔄 Actualizar información del clima"):

    st.cache_data.clear()
    st.rerun()
