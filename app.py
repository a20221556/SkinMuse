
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
@import url('https://fonts.googleapis.com/css2?family=Cormorant+Garamond:wght@400;500;600;700&family=DM+Sans:wght@400;500;600;700&display=swap');

:root {
    --hueso: #F7F4EA;
    --amarillo: #F8EDB9;
    --celeste: #DCEAF0;
    --texto: #51463D;
    --texto-suave: #766B60;
    --blanco: #FFFDFA;
    --linea: #DCD3C5;
}

.stApp {
    background-color: var(--hueso);
}

[data-testid="stAppViewContainer"] {
    background-color: var(--hueso);
}

[data-testid="stHeader"] {
    background-color: var(--hueso);
}

.block-container {
    max-width: 1320px;
    padding-top: 1.5rem;
    padding-bottom: 4rem;
}

h1, h2, h3 {
    font-family: 'Cormorant Garamond', Georgia, serif !important;
    color: var(--texto) !important;
    font-weight: 500 !important;
}

h1 {
    font-size: 3.5rem !important;
    line-height: 0.95 !important;
}

h2 {
    font-size: 2.4rem !important;
}

h3 {
    font-size: 1.8rem !important;
}

p, label, li, .stMarkdown {
    font-family: 'DM Sans', sans-serif;
    color: var(--texto) !important;
}

p {
    line-height: 1.7;
    font-size: 15px;
}

.skin-header {
    position: relative;
    display: flex;
    align-items: center;
    justify-content: space-between;
    background: #FFFDFA;
    border-top: 1px solid var(--linea);
    border-bottom: 1px solid var(--linea);
    padding: 15px 35px;
    margin-bottom: 20px;
    overflow: hidden;
}

.skin-header:before,
.skin-header:after {
    content: "";
    position: absolute;
    top: 0;
    height: 100%;
    width: 65px;
    background: repeating-linear-gradient(
        90deg,
        var(--celeste) 0px,
        var(--celeste) 13px,
        #FFFDFA 13px,
        #FFFDFA 26px
    );
    opacity: 0.8;
}

.skin-header:before {
    left: 0;
}

.skin-header:after {
    right: 0;
}

.skin-logo {
    font-family: 'Cormorant Garamond', Georgia, serif;
    font-size: 43px;
    color: #83A9C1;
    font-weight: 500;
    letter-spacing: -1.5px;
    margin-left: 65px;
}

.skin-tagline {
    font-family: 'Cormorant Garamond', Georgia, serif;
    color: var(--texto-suave);
    font-size: 16px;
    font-style: italic;
    margin-right: 65px;
}

[data-testid="stVerticalBlockBorderWrapper"] {
    background-color: var(--blanco);
    border: 1px solid var(--linea);
    border-radius: 3px;
    padding: 12px;
}

[data-testid="stSelectbox"] label {
    font-family: 'DM Sans', sans-serif;
    color: var(--texto) !important;
    font-size: 15px;
    font-weight: 600;
}

[data-testid="stSelectbox"] > div > div {
    background-color: var(--blanco);
    border: 1px solid var(--linea);
    border-radius: 3px;
    color: var(--texto);
}

.stButton button {
    background-color: var(--celeste);
    color: var(--texto) !important;
    border: 1px solid #C8DCE4;
    border-radius: 3px;
    padding: 0.65rem 1.6rem;
    font-family: 'DM Sans', sans-serif;
    font-size: 14px;
    font-weight: 600;
    transition: 0.25s;
}

.stButton button:hover {
    background-color: var(--amarillo);
    border-color: #E9DDAA;
    color: var(--texto) !important;
}

hr {
    border: none;
    border-top: 1px solid var(--linea);
    margin: 25px 0;
}

[data-testid="stImage"] img {
    border-radius: 2px;
    object-fit: contain;
}

[data-testid="stAlert"] {
    background-color: var(--blanco);
    border: 1px solid var(--linea);
    border-radius: 3px;
}

.stCaption, small {
    color: var(--texto-suave) !important;
}

.skin-label {
    font-family: 'DM Sans', sans-serif;
    font-size: 12px;
    text-transform: uppercase;
    letter-spacing: 2px;
    color: #83A9C1;
    margin-bottom: 8px;
}

.skin-intro {
    font-family: 'Cormorant Garamond', Georgia, serif;
    font-size: 21px;
    font-style: italic;
    color: var(--texto-suave);
    line-height: 1.5;
}

.skin-divider {
    height: 1px;
    background-color: var(--linea);
    margin: 20px 0;
}

.skin-product-name {
    font-family: 'Cormorant Garamond', Georgia, serif;
    font-size: 32px;
    font-weight: 600;
    color: var(--texto);
    margin-bottom: 2px;
}

.skin-brand {
    display: inline-block;
    background-color: var(--amarillo);
    padding: 5px 15px;
    color: var(--texto);
    font-family: 'DM Sans', sans-serif;
    font-size: 12px;
    letter-spacing: 0.5px;
    margin: 4px 0 12px 0;
}

.skin-info {
    font-family: 'DM Sans', sans-serif;
    color: var(--texto);
    font-size: 13px;
    line-height: 1.6;
}

.skin-info strong {
    font-weight: 600;
}

.skin-info-panel {
    background-color: #EDF3F4;
    padding: 13px 15px;
    margin-top: 12px;
}

.skin-note {
    font-family: 'Cormorant Garamond', Georgia, serif;
    font-style: italic;
    font-size: 18px;
    color: var(--texto-suave);
    line-height: 1.5;
}

</style>
""", unsafe_allow_html=True)

productos = pd.read_excel(
    "SKINMUSE - BASE DE DATOS PRODUCTOS.xlsx",
    sheet_name="Base de datos"
)

productos = productos.fillna("")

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
        elif "mixta" in tipo_producto:
            puntaje += 2

    elif tipo_usuario == "Mixta":
        if "mixta" in tipo_producto:
            puntaje += 3
        elif "grasa" in tipo_producto:
            puntaje += 1

    elif tipo_usuario == "Seca":
        if "seca" in tipo_producto or "deshidratada" in tipo_producto:
            puntaje += 3
        elif "normal" in tipo_producto:
            puntaje += 1

    elif tipo_usuario == "Normal":
        if "normal" in tipo_producto:
            puntaje += 3

    elif tipo_usuario == "Sensible":
        if "sensible" in tipo_producto:
            puntaje += 3

    return puntaje

def puntuar_necesidad(ingrediente, necesidad):
    ingrediente = normalizar(ingrediente)

    ingredientes = {
        "Hidratación": [
            "acido hialuronico", "ceramidas", "pantenol",
            "betaina", "mucina", "escualano", "glicerina",
            "acido poliglutamico", "savia de abedul"
        ],
        "Control de grasa y poros": [
            "niacinamida", "te verde", "heartleaf",
            "betaine salicylate", "acido salicilico",
            "poremizing", "bha", "aha", "acido azelaico"
        ],
        "Manchas y tono desigual": [
            "vitamina c", "niacinamida", "alfa arbutina",
            "acido tranexamico", "acido kojico", "arroz",
            "acido azelaico"
        ],
        "Rojeces y sensibilidad": [
            "centella", "heartleaf", "madecassoside",
            "pantenol", "teca", "acido azelaico",
            "ceramidas"
        ],
        "Luminosidad": [
            "vitamina c", "arroz", "propoleo",
            "niacinamida", "alfa arbutina"
        ],
        "Textura y líneas de expresión": [
            "retinal", "retinol", "peptidos",
            "colageno", "aha", "bha", "pha",
            "acido glicolico", "acido lactico"
        ]
    }

    coincidencias = ingredientes.get(necesidad, [])

    for ingrediente_clave in coincidencias:
        if normalizar(ingrediente_clave) in ingrediente:
            return 3

    return 0

def puntuar_categoria(categoria_producto, categoria_usuario):
    categoria_producto = normalizar(categoria_producto)

    if categoria_usuario == "No tengo preferencia":
        return 1

    categorias = {
        "Limpiador": ["limpiador", "desmaquillante"],
        "Tónico": ["tonico", "pads"],
        "Sérum o ampolla": ["serum", "ampolla", "esencia"],
        "Crema hidratante": ["crema", "hidratante", "contorno"],
        "Protector solar": ["protector solar"],
        "Mascarilla": ["mascarilla"]
    }

    opciones = categorias.get(categoria_usuario, [])

    for categoria in opciones:
        if categoria in categoria_producto:
            return 3

    return 0

def mostrar_producto(producto):

    with st.container(border=True):

        columna1, columna2 = st.columns([1, 2.8], gap="large")

        with columna1:
            foto = str(
                producto["URL directa de la foto del producto"]
            ).strip()

            if foto.startswith("http"):
                try:
                    st.image(foto, use_container_width=True)
                except Exception:
                    st.markdown(
                        '<div style="background:#EDF3F4;padding:65px 15px;text-align:center;font-family:Georgia;color:#766B60;">Imagen no disponible</div>',
                        unsafe_allow_html=True
                    )
            else:
                st.markdown(
                    '<div style="background:#EDF3F4;padding:65px 15px;text-align:center;font-family:Georgia;color:#766B60;">Imagen próximamente</div>',
                    unsafe_allow_html=True
                )

        with columna2:

            st.markdown(
                '<div class="skin-product-name">'
                + str(producto["Producto"])
                + '</div>',
                unsafe_allow_html=True
            )

            st.markdown(
                '<span class="skin-brand">'
                + str(producto["Marca"])
                + '</span>',
                unsafe_allow_html=True
            )

            info1, info2, info3 = st.columns(3)

            with info1:
                st.markdown(
                    '<div class="skin-info"><strong>Categoría</strong><br>'
                    + str(producto["Categoría"])
                    + '</div>',
                    unsafe_allow_html=True
                )

            with info2:
                st.markdown(
                    '<div class="skin-info"><strong>Tipo de piel</strong><br>'
                    + str(producto["Tipo de piel"])
                    + '</div>',
                    unsafe_allow_html=True
                )

            with info3:
                st.markdown(
                    '<div class="skin-info"><strong>Ingrediente principal</strong><br>'
                    + str(producto["Ingrediente principal"])
                    + '</div>',
                    unsafe_allow_html=True
                )

            st.markdown(
                '<div class="skin-info-panel">'
                '<div class="skin-info"><strong>Modo de uso</strong><br>'
                + str(producto["Modo de uso"])
                + '</div><br>'
                '<div class="skin-info"><strong>Formato:</strong> '
                + str(producto["Formato"])
                + '</div><br>'
                '<div class="skin-info"><strong>Frecuencia sugerida:</strong> '
                + str(producto["Frecuencia sugerida"])
                + '</div>'
                '</div>',
                unsafe_allow_html=True
            )

if "resultados" not in st.session_state:
    st.session_state.resultados = None

st.markdown("""
<div class="skin-header">
    <div class="skin-logo">SkinMuse</div>
    <div class="skin-tagline">Discover your skin, find your muse.</div>
</div>
""", unsafe_allow_html=True)

opciones = option_menu(
    menu_title=None,
    options=[
        "Inicio",
        "Cuestionario",
        "Resultados",
        "Tiendas"
    ],
    icons=[
        "house",
        "clipboard-heart",
        "stars",
        "geo-alt"
    ],
    default_index=0,
    orientation="horizontal",
    styles={
        "container": {
            "padding": "8px 0px",
            "background-color": "#FFFDFA",
            "border-bottom": "1px solid #DCD3C5",
            "border-radius": "0px"
        },
        "icon": {
            "color": "#83A9C1",
            "font-size": "17px"
        },
        "nav-link": {
            "color": "#51463D",
            "font-size": "14px",
            "font-family": "DM Sans",
            "text-align": "center",
            "margin": "4px",
            "border-radius": "0px"
        },
        "nav-link-selected": {
            "background-color": "#F8EDB9",
            "color": "#51463D",
            "font-weight": "600"
        }
    }
)

if opciones == "Inicio":

    st.markdown(
        '<div class="skin-label">KOREAN SKINCARE · YOUR PERSONAL GUIDE</div>',
        unsafe_allow_html=True
    )

    st.title("Descubre el cuidado que tu piel necesita.")

    columna1, columna2 = st.columns([1.2, 0.8], gap="large")

    with columna1:
        st.markdown("""
        <div class="skin-intro">
        Encuentra productos de skincare coreano que se adapten
        a tu tipo de piel y a tus necesidades.
        </div>
        """, unsafe_allow_html=True)

        st.markdown("---")

        st.write("""
        El mundo del skincare coreano ofrece una gran variedad de
        marcas, productos e ingredientes. Sin embargo, tanta
        información, especialmente la que encontramos en redes
        sociales como TikTok, puede generar confusión al momento
        de elegir qué productos utilizar.

        No todos los productos responden a las mismas necesidades.
        Por eso, conocer nuestro tipo de piel y lo que buscamos
        cuidar es importante al momento de elegir una rutina.

        **SkinMuse** es una plataforma que busca facilitar esta
        elección mediante recomendaciones de productos de skincare
        coreano, considerando el tipo de piel y las necesidades
        de cada persona.

        Nuestro objetivo es ayudarte a descubrir diferentes
        alternativas y tomar decisiones de compra más conscientes
        e informadas.
        """)

    with columna2:
        st.markdown("""
        <div style="
        background:#DCEAF0;
        padding:45px 30px;
        text-align:center;
        margin-top:15px;
        ">
            <div style="
            font-family:'Cormorant Garamond',Georgia;
            font-size:34px;
            color:#51463D;
            font-style:italic;
            ">
            Your skin,<br>your own muse.
            </div>
            <div style="
            font-family:'DM Sans',sans-serif;
            font-size:12px;
            letter-spacing:2px;
            color:#766B60;
            margin-top:18px;
            ">
            SKINCARE MADE PERSONAL
            </div>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("---")

    st.markdown(
        '<div class="skin-label">A MORE PERSONAL ROUTINE</div>',
        unsafe_allow_html=True
    )

    st.subheader("Encuentra productos para ti")

    st.write("""
    Responde nuestro cuestionario y descubre alternativas de
    skincare coreano seleccionadas según tus respuestas.
    """)

elif opciones == "Cuestionario":

    st.markdown(
        '<div class="skin-label">LET’S GET TO KNOW YOUR SKIN</div>',
        unsafe_allow_html=True
    )

    st.title("Conozcamos tu piel.")

    st.markdown("""
    <div class="skin-intro">
    Cada piel tiene necesidades diferentes. Cuéntanos un poco
    sobre la tuya para encontrar productos que podrían adaptarse a ti.
    </div>
    """, unsafe_allow_html=True)

    st.markdown("---")

    tipo_piel = st.selectbox(
        "01. ¿Cómo describirías tu tipo de piel?",
        [
            "Grasa",
            "Mixta",
            "Seca",
            "Normal",
            "Sensible",
            "No estoy segura"
        ]
    )

    necesidad = st.selectbox(
        "02. ¿Qué te gustaría mejorar o cuidar de tu piel?",
        [
            "Hidratación",
            "Control de grasa y poros",
            "Manchas y tono desigual",
            "Rojeces y sensibilidad",
            "Luminosidad",
            "Textura y líneas de expresión"
        ]
    )

    categoria = st.selectbox(
        "03. ¿Qué tipo de producto te interesa?",
        [
            "No tengo preferencia",
            "Limpiador",
            "Tónico",
            "Sérum o ampolla",
            "Crema hidratante",
            "Protector solar",
            "Mascarilla"
        ]
    )

    st.markdown("---")

    if st.button("Descubrir mis recomendaciones"):

        resultados = productos.copy()

        resultados["Puntaje"] = resultados.apply(
            lambda fila:
            puntuar_piel(
                fila["Tipo de piel"],
                tipo_piel
            )
            + puntuar_necesidad(
                fila["Ingrediente principal"],
                necesidad
            )
            + puntuar_categoria(
                fila["Categoría"],
                categoria
            ),
            axis=1
        )

        resultados = resultados.sort_values(
            by="Puntaje",
            ascending=False
        )

        resultados = resultados[
            resultados["Puntaje"] > 0
        ]

        st.session_state.resultados = resultados.head(6)
        st.session_state.tipo_piel = tipo_piel
        st.session_state.necesidad = necesidad
        st.session_state.categoria = categoria

        st.success(
            "Tus recomendaciones están listas. "
            "Ahora puedes revisarlas en la sección Resultados."
        )

elif opciones == "Resultados":

    st.markdown(
        '<div class="skin-label">SELECTED FOR YOUR SKIN</div>',
        unsafe_allow_html=True
    )

    st.title("Tus recomendaciones.")

    if st.session_state.resultados is None:

        st.markdown("""
        <div class="skin-intro">
        Primero completa el cuestionario para descubrir
        los productos que podrían adaptarse a tus necesidades.
        </div>
        """, unsafe_allow_html=True)

    elif len(st.session_state.resultados) == 0:

        st.info(
            "No encontramos coincidencias suficientes. "
            "Puedes volver al cuestionario y probar otras respuestas."
        )

    else:

        st.markdown("""
        <div class="skin-intro">
        Estos productos han sido seleccionados considerando
        tus respuestas y la información de nuestra base de datos.
        </div>
        """, unsafe_allow_html=True)

        st.markdown("---")

        piel_col, necesidad_col, categoria_col = st.columns(3)

        with piel_col:
            st.markdown(
                '<div style="background:#DCEAF0;padding:12px 15px;text-align:center;">'
                '<span class="skin-info"><strong>Tipo de piel</strong><br>'
                + str(st.session_state.tipo_piel)
                + '</span></div>',
                unsafe_allow_html=True
            )

        with necesidad_col:
            st.markdown(
                '<div style="background:#F8EDB9;padding:12px 15px;text-align:center;">'
                '<span class="skin-info"><strong>Necesidad</strong><br>'
                + str(st.session_state.necesidad)
                + '</span></div>',
                unsafe_allow_html=True
            )

        with categoria_col:
            st.markdown(
                '<div style="background:#DCEAF0;padding:12px 15px;text-align:center;">'
                '<span class="skin-info"><strong>Producto de interés</strong><br>'
                + str(st.session_state.categoria)
                + '</span></div>',
                unsafe_allow_html=True
            )

        st.markdown("---")

        for indice, producto in st.session_state.resultados.iterrows():
            mostrar_producto(producto)
            st.markdown("<br>", unsafe_allow_html=True)

        st.markdown("---")

        st.markdown("""
        <div class="skin-note">
        SkinMuse te ayuda a descubrir productos de skincare coreano
        que se ajustan a tu tipo de piel y a tus necesidades.
        Nuestras recomendaciones están diseñadas para orientarte
        en la elección de productos y ayudarte a construir una
        rutina de cuidado más consciente e informada. Para un
        cuidado adecuado de tu piel, puedes complementar estas
        recomendaciones con la orientación de un dermatólogo.
        </div>
        """, unsafe_allow_html=True)

elif opciones == "Tiendas":

    st.markdown(
        '<div class="skin-label">FIND YOUR K-BEAUTY STORE</div>',
        unsafe_allow_html=True
    )

    st.title("Encuentra dónde comprar.")

    st.markdown("""
    <div class="skin-intro">
    ¿No sabes dónde comprar tus productos de skincare coreano?
    ¡No te preocupes! Aquí encontrarás un mapa con tiendas
    disponibles en Lima para que puedas ubicar dónde conseguirlos
    fácilmente.
    </div>
    """, unsafe_allow_html=True)

    st.markdown("---")

    # Aquí se incorporará el mapa cuando esté disponible.
