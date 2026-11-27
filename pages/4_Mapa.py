
import streamlit as st
import folium

from streamlit_folium import st_folium
from modules.design import apply_design


# ==========================================
# CONFIGURACIÓN DE LA PÁGINA
# ==========================================

st.set_page_config(
    page_title="Mapa de Ajalpan | Ajalpan Smart",
    page_icon="🗺️",
    layout="wide"
)

# Aplicar diseño general
apply_design()


# ==========================================
# COORDENADAS DE AJALPAN
# ==========================================

LATITUD = 18.37908
LONGITUD = -97.25867


# ==========================================
# ENCABEZADO
# ==========================================

st.title("🗺️ Mapa interactivo de Ajalpan")

st.markdown(
    "Explora la ubicación geográfica de Ajalpan, Puebla, "
    "mediante este mapa interactivo."
)

st.divider()


# ==========================================
# INFORMACIÓN DE UBICACIÓN
# ==========================================

st.header("📍 Información geográfica")

col1, col2, col3 = st.columns(3)

with col1:

    with st.container(border=True):

        st.metric(
            "🏘️ Municipio",
            "Ajalpan"
        )

with col2:

    with st.container(border=True):

        st.metric(
            "🗺️ Estado",
            "Puebla"
        )

with col3:

    with st.container(border=True):

        st.metric(
            "🌎 País",
            "México"
        )


st.divider()


# ==========================================
# CREACIÓN DEL MAPA
# ==========================================

st.header("🌐 Ubicación geográfica")

st.markdown(
    "Puedes acercar, alejar y desplazarte por el mapa "
    "para explorar la zona."
)

mapa = folium.Map(

    location=[
        LATITUD,
        LONGITUD
    ],

    zoom_start=14,

    tiles="OpenStreetMap",

    control_scale=True

)


# ==========================================
# MARCADOR DE AJALPAN
# ==========================================

folium.Marker(

    location=[
        LATITUD,
        LONGITUD
    ],

    popup=folium.Popup(
        "<b>Ajalpan, Puebla, México</b>",
        max_width=250
    ),

    tooltip="Ajalpan, Puebla",

    icon=folium.Icon(
        color="darkblue",
        icon="info-sign"
    )

).add_to(mapa)


# ==========================================
# CÍRCULO DE REFERENCIA
# ==========================================

folium.Circle(

    location=[
        LATITUD,
        LONGITUD
    ],

    radius=1000,

    color="#13A89E",

    weight=3,

    fill=True,

    fill_color="#13A89E",

    fill_opacity=0.15,

    popup="Área de referencia de 1 km"

).add_to(mapa)


# ==========================================
# MOSTRAR MAPA INTERACTIVO
# ==========================================

with st.container(border=True):

    st_folium(

        mapa,

        width=None,

        height=550,

        use_container_width=True,

        key="mapa_ajalpan"

    )


# ==========================================
# COORDENADAS GEOGRÁFICAS
# ==========================================

st.divider()

st.header("📌 Coordenadas geográficas")

col1, col2 = st.columns(2)

with col1:

    with st.container(border=True):

        st.metric(
            "📍 Latitud",
            f"{LATITUD}"
        )

with col2:

    with st.container(border=True):

        st.metric(
            "📍 Longitud",
            f"{LONGITUD}"
        )


# ==========================================
# INFORMACIÓN TÉCNICA
# ==========================================

with st.expander(
    "🔍 Consultar información técnica del mapa"
):

    st.write("**Municipio:** Ajalpan")

    st.write("**Estado:** Puebla")

    st.write("**País:** México")

    st.write("**Latitud:**", LATITUD)

    st.write("**Longitud:**", LONGITUD)

    st.write("**Nivel de acercamiento:** 14")

    st.write("**Radio de referencia:** 1,000 metros")


# ==========================================
# FUENTES DE INFORMACIÓN
# ==========================================

st.divider()

st.caption(
    "Fuente cartográfica: OpenStreetMap."
)

st.caption(
    "Las coordenadas indican la ubicación geográfica "
    "de referencia de Ajalpan, Puebla."
)

st.caption(
    "AJALPAN SMART | Centro de Información Inteligente"
)
