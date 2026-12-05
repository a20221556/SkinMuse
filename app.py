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
    color: #77716A;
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
    color: #49443E !important;
    font-weight: 600;
}

[data-testid="stSelectbox"] > div > div {
    background-color: #FFFFFF;
    border: 1px solid #EAE8E2;
    border-radius: 4px;
    color: #49443E !important;
}

[data-testid="stImage"] img {
    border-radius: 3px;
    object-fit: contain;
}

hr {
    border-color: #EAE8E2;
}

[data-testid="stAlert"] {
    background-color: #FFFFFF;
    border: 1px solid #EAE8E2;
    border-radius: 4px;
}

.stCaption {
    color: #77716A !important;
}

</style>
""", unsafe_allow_html=True)


# BASE DE DATOS

productos = pd.read_excel(
    "SKINMUSE - BASE DE DATOS PRODUCTOS.xlsx",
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


# MOSTRAR INFORMACIÓN DE CADA PRODUCTO

def mostrar_producto(producto):

    with st.container(border=True):

        columna1, columna2 = st.columns([1, 2.8], gap="large")

        with columna1:

            foto = str(
                producto["URL directa de la foto del producto"]
            ).strip()

            if foto.startswith("http"):
                st.image(foto, use_container_width=True)
            else:
                st.markdown(
                    '<div style="background:#F0F5F6;padding:65px 15px;text-align:center;font-family:Georgia;color:#77716A;">Imagen no disponible</div>',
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


# GUARDAR RESULTADOS

if "resultados" not in st.session_state:
    st.session_state.resultados = None


# ENCABEZADO DE SKINMUSE

st.markdown("""
<div class="skin-header">
    <div class="skin-logo">SkinMuse</div>
    <div class="skin-tagline">Discover your skin, find your muse.</div>
</div>
""", unsafe_allow_html=True)


# MENÚ DE NAVEGACIÓN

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
            "background-color": "#FFFFFF",
            "border-bottom": "1px solid #EAE8E2",
            "border-radius": "0px"
        },
        "icon": {
            "color": "#83A9C1",
            "font-size": "17px"
        },
        "nav-link": {
            "color": "#49443E",
            "font-size": "14px",
            "font-family": "DM Sans",
            "text-align": "center",
            "margin": "4px",
            "border-radius": "2px"
        },
        "nav-link-selected": {
            "background-color": "#DCEAF0",
            "color": "#49443E",
            "font-weight": "600"
        }
    }
)


# PÁGINA DE INICIO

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

        st.image(
            "https://images.unsplash.com/photo-1778517436057-4ed5f9fe95bd?auto=format&fit=crop&fm=jpg&ixid=NHwxMjA3fDA%3D&ixlib=rb-4.1.0&q=60&w=3000",
            use_container_width=True
        )

        st.markdown("""
        <div style="
        background:#F8EDB9;
        padding:55px 30px;
        text-align:center;
        margin-top:15px;
        ">
            <div style="
            font-family:'Playfair Display',Georgia;
            font-size:34px;
            color:#49443E;
            font-style:italic;
            ">
            Your skin,<br>your own muse.
            </div>
            <div style="
            font-family:'DM Sans',sans-serif;
            font-size:11px;
            letter-spacing:2px;
            color:#77716A;
            margin-top:18px;
            ">
            SKINCARE MADE PERSONAL
            </div>
        </div>
        """, unsafe_allow_html=True)

        st.markdown("""
        <div style="
        background:#F8EDB9;
        padding:55px 30px;
        text-align:center;
        margin-top:15px;
        ">
            <div style="
            font-family:'Playfair Display',Georgia;
            font-size:34px;
            color:#49443E;
            font-style:italic;
            ">
            Your skin,<br>your own muse.
            </div>
            <div style="
            font-family:'DM Sans',sans-serif;
            font-size:11px;
            letter-spacing:2px;
            color:#77716A;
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


# PÁGINA DEL CUESTIONARIO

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


# PÁGINA DE RESULTADOS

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
                '<div style="background:#DCEAF0;padding:12px;text-align:center;">'
                '<span class="skin-info"><strong>Tipo de piel</strong><br>'
                + str(st.session_state.tipo_piel)
                + '</span></div>',
                unsafe_allow_html=True
            )

        with necesidad_col:
            st.markdown(
                '<div style="background:#F8EDB9;padding:12px;text-align:center;">'
                '<span class="skin-info"><strong>Necesidad</strong><br>'
                + str(st.session_state.necesidad)
                + '</span></div>',
                unsafe_allow_html=True
            )

        with categoria_col:
            st.markdown(
                '<div style="background:#DCEAF0;padding:12px;text-align:center;">'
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


# PÁGINA DE TIENDAS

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
    
    #Se incorpora el mapa interactivo de SkinMuse
    with open("Mapa_SkinMuse (1).html", "r", encoding="utf-8") as archivo:
        mapa_html = archivo.read()

    #Se muestra el mapa dentro de la aplicacion
    components.html(mapa_html, height=750, scrolling=True)


