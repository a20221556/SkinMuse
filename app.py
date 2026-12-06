import streamlit as st
import pandas as pd
import unicodedata
from streamlit_option_menu import option_menu
import streamlit.components.v1 as components
st.set_page_config(
    page_title="SkinMuse",
    page_icon="✳",
    layout="wide"
)

# DISEÑO DE LA APLICACIÓN

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Playfair+Display:wght@400;500;600&display=swap');

:root {
    --hueso: #FAF9F5;
    --amarillo: #F8EDB9;
    --celeste: #DCEAF0;
    --texto: #49443E;
    --texto-suave: #77716A;
    --blanco: #FFFFFF;
    --linea: #EAE8E2;
}

.stApp,
[data-testid="stAppViewContainer"],
[data-testid="stHeader"] {
    background-color: #FAF9F5;
}

.block-container {
    max-width: 1250px;
    padding-top: 1.5rem;
    padding-bottom: 4rem;
}

h1, h2, h3 {
    font-family: 'Playfair Display', Georgia, serif !important;
    color: #49443E !important;
    font-weight: 400 !important;
}

h1 {
    font-size: 3rem !important;
}

h2 {
    font-size: 2.3rem !important;
}

h3 {
    font-size: 1.8rem !important;
}

p, label, li, .stMarkdown {
    font-family: 'DM Sans', sans-serif;
    color: #49443E !important;
    line-height: 1.7;
}

.skin-header {
    background: #FFFFFF;
    border-bottom: 1px solid #EAE8E2;
    padding: 12px 25px;
    margin-bottom: 15px;
}

.skin-logo {
    font-family: 'Playfair Display', Georgia, serif;
    font-size: 56px;
    color: #83A9C1;
    font-weight: 400;
    letter-spacing: -1px;
}

.skin-tagline {
    font-family: 'DM Sans', sans-serif;
    color: #77716A;
    font-size: 12px;
    letter-spacing: 1px;
}

.skin-label {
    font-family: 'DM Sans', sans-serif;
    font-size: 11px;
    letter-spacing: 2px;
    color: #83A9C1;
    margin-bottom: 12px;
}

.skin-intro {
    font-family: 'Playfair Display', Georgia, serif;
    font-size: 21px;
    color: #000000;
    font-style: italic;
    line-height: 1.6;
}

.skin-product-name {
    font-family: 'Playfair Display', Georgia, serif;
    font-size: 29px;
    color: #49443E;
    font-weight: 500;
}

.skin-brand {
    display: inline-block;
    background-color: #F8EDB9;
    padding: 4px 12px;
    color: #49443E;
    font-family: 'DM Sans', sans-serif;
    font-size: 12px;
    margin: 5px 0 12px;
}

.skin-info {
    font-family: 'DM Sans', sans-serif;
    color: #625D56;
    font-size: 13px;
    line-height: 1.6;
}

.skin-info-panel {
    background-color: #F0F5F6;
    padding: 18px;
    margin-top: 15px;
    margin-right: 15px;
    margin-bottom: 10px;
    box-sizing: border-box;
    border-radius: 3px;
}

.skin-note {
    font-family: 'DM Sans', sans-serif;
    font-size: 13px;
    color: #77716A;
    line-height: 1.8;
}

[data-testid="stVerticalBlockBorderWrapper"] {
    background-color: #FFFFFF;
    border: 1px solid #EAE8E2;
    border-radius: 4px;
    padding: 12px;
}

.stButton button {
    background-color: #DCEAF0;
    color: #49443E !important;
    border: 1px solid #D0E1E7;
    border-radius: 4px;
    padding: 10px 24px;
    font-family: 'DM Sans', sans-serif;
    font-weight: 500;
}

.stButton button:hover {
    background-color: #F8EDB9;
    color: #49443E !important;
}

[data-testid="stSelectbox"] label {
    color: #000000 !important;
    font-weight: 600;
}

[data-testid="stSelectbox"] > div > div {
    background-color: #FFFFFF;
    border: 1px solid #EAE8E2;
    border-radius: 4px;
    color: #000000 !important;
}

[data-testid="stImage"] img {
    border-radius: 3px;
    object-fit: contain;
}

hr {
    border-color: #EAE8E2;
}

[data-testid="stAlert"] {
    background-color: #FFF9E8 !important;
    border: 1px solid #EAE2C8;
    border-radius: 4px;
    color: #000000 !important;
}

[data-testid="stAlert"] * {
    color: #000000 !important;
}
.stCaption {
    color: #77716A !important;
}

</style>
""", unsafe_allow_html=True)


# BASE DE DATOS

productos = pd.read_excel(
    "SKINMUSE - BASE DE DATOS PRODUCTOS .xlsx",
    sheet_name="Base de datos"
)

productos = productos.fillna("")


# FUNCIONES PARA RECOMENDACIONES

def normalizar(texto):
    texto = str(texto).lower()
    texto = unicodedata.normalize("NFD", texto)
    texto = "".join(
        letra for letra in texto
        if unicodedata.category(letra) != "Mn"
    )
    return texto


def puntuar_piel(tipo_producto, tipo_usuario):
    tipo_producto = normalizar(tipo_producto)

    if tipo_usuario == "No estoy segura":
        return 1

    if "no aplica" in tipo_producto:
        return 0

    puntaje = 0

    if "todo tipo" in tipo_producto:
        puntaje += 3

    if tipo_usuario == "Grasa":
        if "grasa" in tipo_producto:
            puntaje += 3
        if "mixta" in tipo_producto:
            puntaje += 1

    elif tipo_usuario == "Mixta":
        if "mixta" in tipo_producto:
            puntaje += 3
        if "grasa" in tipo_producto:
            puntaje += 1

    elif tipo_usuario == "Seca":
        if "seca" in tipo_producto:
            puntaje += 3

    elif tipo_usuario == "Normal":
        if "normal" in tipo_producto:
            puntaje += 3

    elif tipo_usuario == "Sensible":
        if "sensible" in tipo_producto:
            puntaje += 3

    return puntaje


def puntuar_necesidad(necesidad_producto, necesidad_usuario):
    necesidad_producto = normalizar(necesidad_producto)
    necesidad_usuario = normalizar(necesidad_usuario)

    if necesidad_usuario in necesidad_producto:
        return 3

    palabras_clave = {
        "Hidratación": ["hidratacion", "humectacion", "sequedad"],
        "Control de grasa y poros": ["grasa", "sebo", "poros"],
        "Manchas y tono desigual": ["manchas", "pigmentacion", "tono desigual"],
        "Rojeces y sensibilidad": ["rojeces", "sensibilidad", "calmante"],
        "Luminosidad": ["luminosidad", "iluminar", "brillo"],
        "Textura y líneas de expresión": ["textura", "arrugas", "lineas de expresion"]
    }

    for palabra in palabras_clave.get(necesidad_usuario, []):
        if palabra in necesidad_producto:
            return 2

    return 0
