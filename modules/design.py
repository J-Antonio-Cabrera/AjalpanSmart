
import streamlit as st
import base64
from pathlib import Path


def apply_design():

    # ==========================================
    # CARGAR FOTOGRAFIA DE AJALPAN
    # ==========================================

    project_folder = Path(__file__).resolve().parent.parent
    image_path = project_folder / "assets" / "ajalpan.jpg"

    with open(image_path, "rb") as imagen:
        imagen_base64 = base64.b64encode(
            imagen.read()
        ).decode()

    # ==========================================
    # ESTILOS GENERALES
    # ==========================================

    css = """
    <style>

    /* FONDO GENERAL */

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

    /* CONTENIDO */

    .block-container {
        padding-top: 2.5rem;
        padding-bottom: 3rem;
        max-width: 1450px;
    }

    /* ENCABEZADOS */

    h1, h2, h3, h4 {
        color: #123B50 !important;
        font-weight: 750 !important;
    }

    /* MENU LATERAL */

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

    /* HOVER */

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

    /* TARJETAS DE METRICAS */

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

    /* BOTONES */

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
    }

    /* CONTENEDORES */

    [data-testid="stVerticalBlockBorderWrapper"] {
        background-color: rgba(255, 255, 255, 0.94);
        border-radius: 12px;
        border: 1px solid #D8EAE7;
    }

    /* EXPANDERS */

    [data-testid="stExpander"] {
        background-color: rgba(255, 255, 255, 0.94);
        border-radius: 12px;
        border: 1px solid #D8EAE7;
    }

    /* TABLAS */

    [data-testid="stDataFrame"] {
        background-color: rgba(255, 255, 255, 0.96);
        border-radius: 12px;
    }

    /* MENSAJES */

    [data-testid="stAlert"] {
        background-color: rgba(255, 255, 255, 0.94);
        border-radius: 12px;
    }

    /* DIVISORES */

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
