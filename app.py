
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
    padding-top: 2rem;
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
    font-size: 40px;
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
    line-height: 1.6;
}

.skin-divider {
    height: 1px;
    background-color: #EAE8E2;
    margin: 22px 0;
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
    padding: 14px;
    margin-top: 15px;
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
    border-radius: 5px;
    padding: 12px;
}

.stButton button {
    background-color: #DCEAF0;
    color: #49443E !important;
    border: none;
    border-radius: 4px;
    padding: 10px 24px;
    font-family: 'DM Sans', sans-serif;
    font-weight: 500;
}

.stButton button:hover {
    background-color: #F8EDB9;
    color: #49443E !important;
}

[data-testid="stSelectbox"] > div > div {
    background-color: #FFFFFF;
    border: 1px solid #EAE8E2;
    border-radius: 4px;
}

[data-testid="stImage"] img {
    border-radius: 3px;
    object-fit: contain;
}

hr {
    border-color: #EAE8E2;
}

