import streamlit as st
import pandas as pd
import unicodedata
from streamlit_option_menu import option_menu

st.set_page_config(
    page_title="SkinMuse",
    page_icon="✳",
    layout="wide"
)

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
    color: #77716A;
    font-style: italic;

