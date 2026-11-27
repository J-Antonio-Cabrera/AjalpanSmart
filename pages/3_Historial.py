
import streamlit as st
import pandas as pd
import plotly.express as px
import requests

from modules.weather import get_location
from modules.historical import get_historical_weather
from modules.design import apply_design


# ==========================================
# CONFIGURACIÓN DE LA PÁGINA
# ==========================================

st.set_page_config(
    page_title="Historial | Ajalpan Smart",
    page_icon="📊",
    layout="wide"
)

# Aplicar diseño general de Ajalpan Smart
apply_design()


# ==========================================
# ENCABEZADO
# ==========================================

st.title("📊 Historial Meteorológico")

st.markdown(
    "Consulta el comportamiento histórico del clima "
    "en Ajalpan, Puebla, seleccionando el periodo que deseas analizar."
)

st.divider()


# ==========================================
# OBTENER UBICACIÓN
# ==========================================

@st.cache_data(ttl=86400)
def load_location():
    return get_location()


try:

    location = load_location()

    latitude = location["latitude"]
    longitude = location["longitude"]

    st.success(
        f"📍 Ubicación: {location['name']}, "
        f"{location.get('admin1', 'Puebla')}, "
        f"{location.get('country', 'México')}"
    )

except Exception as error:

    st.error(
        f"Error al obtener la ubicación: {error}"
    )

    st.stop()


# ==========================================
# SELECCIÓN DE FECHAS
# ==========================================

st.header("📅 Selecciona el periodo de consulta")

col1, col2 = st.columns(2)

with col1:

    start_date = st.date_input(
        "Fecha inicial",
        value=pd.Timestamp("2025-01-01").date()
    )

with col2:

    end_date = st.date_input(
        "Fecha final",
        value=pd.Timestamp("2025-01-07").date()
    )


# ==========================================
# CONSULTAR HISTORIAL
# ==========================================

if st.button(
    "🔍 Consultar historial",
    type="primary"
):

    if start_date > end_date:

        st.error(
            "La fecha inicial no puede ser mayor que la fecha final."
        )

    else:

        try:

            with st.spinner(
                "Consultando información meteorológica..."
            ):

                data = get_historical_weather(
                    latitude,
                    longitude,
                    start_date.strftime("%Y-%m-%d"),
                    end_date.strftime("%Y-%m-%d")
                )

            daily = data.get("daily", {})

            if not daily or not daily.get("time"):

                st.warning(
                    "No se encontraron datos para este periodo."
                )

            else:

                df = pd.DataFrame({

                    "Fecha": daily["time"],

                    "Temperatura máxima (°C)": daily[
                        "temperature_2m_max"
                    ],

                    "Temperatura mínima (°C)": daily[
                        "temperature_2m_min"
                    ],

                    "Precipitación (mm)": daily[
                        "precipitation_sum"
                    ]

                })

                df["Fecha"] = pd.to_datetime(
                    df["Fecha"]
                )


                # ==================================
                # RESUMEN DEL PERIODO
                # ==================================

                st.divider()

                st.header("📈 Resumen del periodo")

                c1, c2, c3 = st.columns(3)

                with c1:

                    with st.container(border=True):

                        st.metric(
                            "🌡️ Temperatura máxima",
                            f"{df['Temperatura máxima (°C)'].max():.1f} °C"
                        )

                with c2:

                    with st.container(border=True):

                        st.metric(
                            "❄️ Temperatura mínima",
                            f"{df['Temperatura mínima (°C)'].min():.1f} °C"
                        )

                with c3:

                    with st.container(border=True):

                        st.metric(
                            "🌧️ Precipitación acumulada",
                            f"{df['Precipitación (mm)'].sum():.1f} mm"
                        )


                # ==================================
                # GRÁFICA DE TEMPERATURAS
                # ==================================

                st.divider()

                st.header("🌡️ Temperaturas históricas")

                temperaturas = df.melt(

                    id_vars="Fecha",

                    value_vars=[
                        "Temperatura máxima (°C)",
                        "Temperatura mínima (°C)"
                    ],

                    var_name="Tipo",

                    value_name="Temperatura"

                )

                fig_temp = px.line(

                    temperaturas,

                    x="Fecha",

                    y="Temperatura",

                    color="Tipo",

                    markers=True,

                    title="Temperaturas máximas y mínimas",

                    color_discrete_sequence=[
                        "#13A89E",
                        "#123B50"
                    ]

                )

                fig_temp.update_layout(

                    xaxis_title="Fecha",

                    yaxis_title="Temperatura (°C)",

                    hovermode="x unified",

                    plot_bgcolor="white",

                    paper_bgcolor="white",

                    font_color="#123B50",

                    title_font_color="#123B50"

                )

                st.plotly_chart(
                    fig_temp,
                    use_container_width=True
                )


                # ==================================
                # GRÁFICA DE PRECIPITACIÓN
                # ==================================

                st.divider()

                st.header("🌧️ Precipitación diaria")

                fig_rain = px.bar(

                    df,

                    x="Fecha",

                    y="Precipitación (mm)",

                    title="Precipitación por día",

                    color_discrete_sequence=[
                        "#13A89E"
                    ]

                )

                fig_rain.update_layout(

                    xaxis_title="Fecha",

                    yaxis_title="Precipitación (mm)",

                    plot_bgcolor="white",

                    paper_bgcolor="white",

                    font_color="#123B50",

                    title_font_color="#123B50"

                )

                st.plotly_chart(
                    fig_rain,
                    use_container_width=True
                )


                # ==================================
                # TABLA DE DATOS HISTÓRICOS
                # ==================================

                st.divider()

                st.header("📋 Datos históricos")

                st.dataframe(

                    df,

                    use_container_width=True,

                    hide_index=True

                )


                # ==================================
                # DESCARGAR INFORMACIÓN
                # ==================================

                st.download_button(

                    "📥 Descargar historial CSV",

                    data=df.to_csv(
                        index=False
                    ).encode("utf-8-sig"),

                    file_name="historial_ajalpan.csv",

                    mime="text/csv"

                )


        except requests.exceptions.RequestException as error:

            st.error(
                f"Error al consultar Open-Meteo: {error}"
            )

        except Exception as error:

            st.error(
                f"Error inesperado: {error}"
            )

            with st.expander("Consultar detalles del error"):

                st.code(str(error))


# ==========================================
# INFORMACIÓN FINAL
# ==========================================

st.divider()

st.caption(
    "Fuente: Open-Meteo Historical Weather API."
)

st.caption(
    "AJALPAN SMART | Centro de Información Inteligente"
)
