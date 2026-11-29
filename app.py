
import streamlit as st
import pandas as pd
import unicodedata
from streamlit_option_menu import option_menu

st.set_page_config(
    page_title="SkinMuse",
    page_icon="🫧",
    layout="wide"
)

st.markdown("""
<style>
.stApp {
    background-color: #F7F4EA;
}

.block-container {
    padding-top: 2rem;
    padding-bottom: 3rem;
}

h1 {
    color: #625F55;
    font-family: 'Arial', sans-serif;
    font-weight: 400;
}

h2, h3 {
    color: #625F55;
    font-weight: 400;
}

p, label, .stMarkdown {
    color: #625F55;
}

[data-testid="stSelectbox"] > div > div {
    background-color: #F8EDB9;
    border: 1px solid #E9DFAF;
    border-radius: 12px;
}

.stButton button {
    background-color: #DCEFF3;
    color: #625F55;
    border: 1px solid #C8E2E8;
    border-radius: 20px;
    padding: 0.55rem 1.5rem;
    font-weight: 500;
}

.stButton button:hover {
    background-color: #F8EDB9;
    color: #625F55;
    border: 1px solid #E9DFAF;
}

[data-testid="stAlert"] {
    background-color: #F8EDB9;
    border-radius: 14px;
}

hr {
    border-color: #DCEFF3;
}

[data-testid="stImage"] {
    border-radius: 14px;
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

    if "no recomendado" in tipo_producto:
        if tipo_usuario == "Sensible":
            return -3

    if "todo tipo" in tipo_producto:
        puntaje = 3
    else:
        puntaje = 0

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
            "acido hialuronico",
            "ceramidas",
            "pantenol",
            "betaina",
            "mucina",
            "escualano",
            "glicerina",
            "acido poliglutamico",
            "savia de abedul"
        ],
        "Control de grasa y poros": [
            "niacinamida",
            "te verde",
            "heartleaf",
            "betaine salicylate",
            "acido salicilico",
            "poremizing",
            "bha",
            "aha",
            "acido azelaico"
        ],
        "Manchas y tono desigual": [
            "vitamina c",
            "niacinamida",
            "alfa arbutina",
            "acido tranexamico",
            "acido kojico",
            "arroz",
            "acido azelaico"
        ],
        "Rojeces y sensibilidad": [
            "centella",
            "heartleaf",
            "madecassoside",
            "pantenol",
            "teca",
            "acido azelaico",
            "ceramidas"
        ],
        "Luminosidad": [
            "vitamina c",
            "arroz",
            "propoleo",
            "niacinamida",
            "alfa arbutina"
        ],
        "Textura y líneas de expresión": [
            "retinal",
            "retinol",
            "peptidos",
            "colageno",
            "aha",
            "bha",
            "pha",
            "acido glicolico",
            "acido lactico"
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
        "Limpiador": [
            "limpiador",
            "desmaquillante"
        ],
        "Tónico": [
            "tonico",
            "pads"
        ],
        "Sérum o ampolla": [
            "serum",
            "ampolla",
            "esencia"
        ],
        "Crema hidratante": [
            "crema",
            "hidratante",
            "contorno"
        ],
        "Protector solar": [
            "protector solar"
        ],
        "Mascarilla": [
            "mascarilla"
        ]
    }

    opciones = categorias.get(categoria_usuario, [])

    for categoria in opciones:
        if categoria in categoria_producto:
            return 3

    return 0

def mostrar_producto(producto):
    st.markdown("---")

    columna1, columna2 = st.columns([1, 2])

    with columna1:
        foto = str(producto["URL directa de la foto del producto"]).strip()

        if foto.startswith("http"):
            try:
                st.image(foto, width=220)
            except Exception:
                st.info("Fotografía no disponible.")
        else:
            st.info("Fotografía próximamente disponible.")

    with columna2:
        st.subheader(producto["Producto"])

        st.write("**Marca:**", producto["Marca"])
        st.write("**Categoría:**", producto["Categoría"])
        st.write("**Tipo de piel:**", producto["Tipo de piel"])
        st.write("**Ingrediente principal:**", producto["Ingrediente principal"])
        st.write("**Modo de uso:**", producto["Modo de uso"])
        st.write("**Formato:**", producto["Formato"])
        st.write("**Frecuencia sugerida:**", producto["Frecuencia sugerida"])

        if producto["Estado del enlace"]:
            st.caption(
                "Estado de la fotografía: "
                + str(producto["Estado del enlace"])
            )

if "resultados" not in st.session_state:
    st.session_state.resultados = None

opciones = option_menu(
    menu_title="SkinMuse",
    options=[
        "Inicio",
        "Cuestionario",
        "Resultados",
        "Tiendas"
    ],
    icons=[
        "house-heart",
        "clipboard-heart",
        "stars",
        "geo-alt"
    ],
    menu_icon="flower1",
    default_index=0,
    orientation="horizontal",
    styles={
        "container": {
            "padding": "8px",
            "background-color": "#F8EDB9",
            "border-radius": "18px"
        },
        "icon": {
            "color": "#625F55",
            "font-size": "17px"
        },
        "nav-link": {
            "color": "#625F55",
            "font-size": "14px",
            "text-align": "center",
            "margin": "4px",
            "border-radius": "12px"
        },
        "nav-link-selected": {
            "background-color": "#DCEFF3",
            "color": "#625F55",
            "font-weight": "600"
        }
    }
)

if opciones == "Inicio":

    st.title("SkinMuse")

    st.subheader(
        "Encuentra el skincare coreano que se adapta a ti."
    )

    st.markdown("""
    El mundo del skincare coreano ofrece una gran variedad de marcas,
    productos e ingredientes. Sin embargo, tanta información,
    especialmente la que encontramos en redes sociales como TikTok,
    puede generar confusión al momento de elegir qué productos utilizar.

    No todos los productos responden a las mismas necesidades.
    Por eso, conocer nuestro tipo de piel y lo que buscamos cuidar
    es importante al momento de elegir una rutina.

    **SkinMuse** es una plataforma que busca facilitar esta elección
    mediante recomendaciones de productos de skincare coreano,
    considerando el tipo de piel y las necesidades de cada persona.

    Nuestro objetivo es ayudarte a descubrir diferentes alternativas
    y tomar decisiones de compra más conscientes e informadas.
    """)

    st.markdown("---")

    st.subheader(
        "Descubre qué productos podrían adaptarse a tu piel"
    )

    st.write("""
    Responde nuestro cuestionario y conoce productos de skincare
    coreano seleccionados según tus respuestas.
    """)

elif opciones == "Cuestionario":

    st.title("Conozcamos tu piel")

    st.write("""
    Responde estas preguntas para encontrar productos
    que podrían adaptarse a tus necesidades.
    """)

    tipo_piel = st.selectbox(
        "1. ¿Cómo describirías tu tipo de piel?",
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
        "2. ¿Qué te gustaría mejorar o cuidar de tu piel?",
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
        "3. ¿Qué tipo de producto te interesa?",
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

    if st.button("Ver mis recomendaciones"):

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
            "¡Listo! Tus recomendaciones están preparadas. "
            "Entra a la sección Resultados para conocerlas."
        )

elif opciones == "Resultados":

    st.title("Tus recomendaciones")

    if st.session_state.resultados is None:

        st.info(
            "Primero completa el cuestionario para conocer "
            "tus recomendaciones."
        )

    elif len(st.session_state.resultados) == 0:

        st.warning(
            "No encontramos coincidencias suficientes. "
            "Puedes volver al cuestionario y probar otras respuestas."
        )

    else:

        st.write("""
        Estos productos han sido seleccionados considerando
        tus respuestas y la información de nuestra base de datos.
        """)

        st.markdown(
            "**Tipo de piel:** "
            + st.session_state.tipo_piel
        )

        st.markdown(
            "**Necesidad:** "
            + st.session_state.necesidad
        )

        st.markdown(
            "**Producto de interés:** "
            + st.session_state.categoria
        )

        st.markdown("---")

        for indice, producto in st.session_state.resultados.iterrows():
            mostrar_producto(producto)

        st.markdown("---")

        st.caption("""
        SkinMuse te ayuda a descubrir productos de skincare coreano
        que se ajustan a tu tipo de piel y a tus necesidades.
        Nuestras recomendaciones están diseñadas para orientarte
        en la elección de productos y ayudarte a construir una
        rutina de cuidado más consciente e informada. Para un
        cuidado adecuado de tu piel, puedes complementar estas
        recomendaciones con la orientación de un dermatólogo.
        """)

elif opciones == "Tiendas":

    st.title("¿Dónde comprar skincare coreano?")

    st.write("""
    ¿No sabes dónde comprar tus productos de skincare coreano?
    ¡No te preocupes! Aquí encontrarás un mapa con tiendas disponibles
    en Lima para que puedas ubicar dónde conseguirlos fácilmente.
    """)

    # Aquí se incorporará el mapa cuando esté disponible.

