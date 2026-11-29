
import streamlit as st
from streamlit_option_menu import option_menu
import streamlit.components.v1 as components
import pandas as pd

st.set_page_config(
    page_title="SkinMuse",
    page_icon="♡",
    layout="wide"
)

st.markdown("""
<style>
.stApp {
    background-color: #FBFAF7;
    color: #51483F;
}

h1, h2, h3 {
    color: #51483F;
}

.titulo {
    font-family: Georgia, serif;
    font-size: 55px;
    text-align: center;
    color: #51483F;
}

.subtitulo {
    text-align: center;
    letter-spacing: 3px;
    color: #8B8177;
}

.stButton > button {
    background-color: #DCEAE8;
    color: #51483F;
    border-radius: 20px;
    border: none;
}
</style>
""", unsafe_allow_html=True)

productos = pd.read_excel(
    "SkinMuse_base_actualizada_Medicube_y_fotos.xlsx",
    sheet_name="Base de datos"
)

st.markdown(
    '<p class="titulo">SkinMuse</p>',
    unsafe_allow_html=True
)

st.markdown(
    '<p class="subtitulo">DISCOVER YOUR SKIN</p>',
    unsafe_allow_html=True
)

opciones = option_menu(
    menu_title=None,
    options=["Inicio", "Cuestionario", "Productos", "Tiendas"],
    icons=["house-heart", "clipboard-heart", "stars", "shop"],
    menu_icon="cast",
    default_index=0,
    orientation="horizontal"
)

if opciones == "Inicio":

    st.title("Discover your skin")

    st.write("""
    Bienvenida a SkinMuse, una plataforma creada para
    ayudarte a descubrir productos de skincare coreano
    según las características y necesidades de tu piel.
    """)

    col1, col2 = st.columns(2)

    with col1:
        st.subheader("Conoce tu piel")
        st.write("""
        Responde un breve cuestionario para identificar
        tu tipo de piel y tus principales necesidades.
        """)

    with col2:
        st.subheader("Descubre tu rutina")
        st.write("""
        Encuentra recomendaciones a partir de nuestra
        base de datos de productos de skincare coreano.
        """)

elif opciones == "Cuestionario":

    st.title("Conozcamos tu piel")

    st.write("""
    Responde las siguientes preguntas para encontrar
    productos relacionados con tus necesidades.
    """)

    tipo_piel = st.selectbox(
        "1. ¿Cuál es tu tipo de piel?",
        ["Grasa", "Seca", "Mixta", "Normal", "Sensible"]
    )

    necesidades = st.multiselect(
        "2. ¿Qué necesidades tiene tu piel?",
        [
            "Hidratación",
            "Acné e imperfecciones",
            "Manchas y tono desigual",
            "Rojeces y sensibilidad",
            "Textura y poros",
            "Luminosidad"
        ]
    )

    categorias = productos["Categoría"].dropna().unique().tolist()

    categoria = st.multiselect(
        "3. ¿Qué tipo de productos te interesan?",
        categorias
    )

    sensibilidad = st.selectbox(
        "4. ¿Cómo describirías la sensibilidad de tu piel?",
        [
            "Poco sensible",
            "Moderadamente sensible",
            "Muy sensible"
        ]
    )

    if st.button("Descubrir mis recomendaciones"):

        if len(necesidades) == 0:

            st.warning("Selecciona al menos una necesidad de tu piel.")

        else:

            recomendaciones = []

            palabras = {
                "Hidratación": [
                    "hialurónico", "hyaluronic", "ceramida",
                    "ceramide", "pantenol", "panthenol",
                    "glicerina", "glycerin"
                ],
                "Acné e imperfecciones": [
                    "salicílico", "salicylic", "bha",
                    "tea tree", "heartleaf", "centella"
                ],
                "Manchas y tono desigual": [
                    "niacinamida", "niacinamide",
                    "vitamina c", "vitamin c", "arbutin"
                ],
                "Rojeces y sensibilidad": [
                    "centella", "heartleaf", "pantenol",
                    "panthenol", "ceramida", "allantoin"
                ],
                "Textura y poros": [
                    "bha", "aha", "salicílico",
                    "salicylic", "glicólico", "niacinamida"
                ],
                "Luminosidad": [
                    "vitamina c", "niacinamida",
                    "arbutin", "pdrn"
                ]
            }

            for indice, producto in productos.iterrows():

                tipo_registrado = str(producto["Tipo de piel"]).lower()

                coincide_piel = (
                    "todo tipo" in tipo_registrado
                    or tipo_piel.lower() in tipo_registrado
                )

                coincide_categoria = (
                    len(categoria) == 0
                    or producto["Categoría"] in categoria
                )

                coincidencias = []

                ingrediente = str(
                    producto["Ingrediente principal"]
                ).lower()

                for necesidad in necesidades:

                    for palabra in palabras[necesidad]:

                        if palabra in ingrediente:

                            if necesidad not in coincidencias:
                                coincidencias.append(necesidad)

                if coincide_piel and coincide_categoria:

                    if len(coincidencias) > 0:

                        recomendaciones.append({
                            "producto": producto,
                            "coincidencias": coincidencias
                        })

            st.subheader("Tus recomendaciones")

            if len(recomendaciones) == 0:

                st.info("""
                No encontramos coincidencias específicas
                con tus respuestas. Puedes modificar tus
                selecciones para explorar otras opciones.
                """)

            else:

                st.success(
                    "Encontramos productos relacionados "
                    "con tus respuestas."
                )

                for resultado in recomendaciones[:10]:

                    producto = resultado["producto"]

                    col1, col2 = st.columns([1, 2])

                    with col1:

                        foto = producto[
                            "URL directa de la foto del producto"
                        ]

                        if pd.notna(foto) and str(foto).startswith("http"):
                            st.image(foto, use_container_width=True)

                    with col2:

                        st.subheader(producto["Producto"])
                        st.write("Marca:", producto["Marca"])
                        st.write("Categoría:", producto["Categoría"])
                        st.write(
                            "Ingrediente principal:",
                            producto["Ingrediente principal"]
                        )
                        st.write(
                            "Tipo de piel:",
                            producto["Tipo de piel"]
                        )
                        st.write("Modo de uso:", producto["Modo de uso"])
                        st.write(
                            "Frecuencia:",
                            producto["Frecuencia sugerida"]
                        )
                        st.write(
                            "Necesidades relacionadas:",
                            ", ".join(resultado["coincidencias"])
                        )

                    st.divider()

            st.caption(
                "Las recomendaciones son orientativas y no "
                "reemplazan una evaluación dermatológica."
            )

elif opciones == "Productos":

    st.title("Explora nuestros productos")

    st.write("""
    Descubre los productos de skincare coreano
    registrados en nuestra base de datos.
    """)

    marcas = productos["Marca"].dropna().unique().tolist()

    marca = st.selectbox(
        "Selecciona una marca",
        ["Todas"] + marcas
    )

    categorias = productos["Categoría"].dropna().unique().tolist()

    categoria = st.selectbox(
        "Selecciona una categoría",
        ["Todas"] + categorias
    )

    catalogo = productos.copy()

    if marca != "Todas":
        catalogo = catalogo[catalogo["Marca"] == marca]

    if categoria != "Todas":
        catalogo = catalogo[catalogo["Categoría"] == categoria]

    st.write("Productos encontrados:", len(catalogo))

    for indice, producto in catalogo.iterrows():

        col1, col2 = st.columns([1, 2])

        with col1:

            foto = producto[
                "URL directa de la foto del producto"
            ]

            if pd.notna(foto) and str(foto).startswith("http"):
                st.image(foto, use_container_width=True)

        with col2:

            st.subheader(producto["Producto"])
            st.write("Marca:", producto["Marca"])
            st.write("Categoría:", producto["Categoría"])
            st.write(
                "Ingrediente principal:",
                producto["Ingrediente principal"]
            )
            st.write("Tipo de piel:", producto["Tipo de piel"])
            st.write("Modo de uso:", producto["Modo de uso"])
            st.write(
                "Frecuencia sugerida:",
                producto["Frecuencia sugerida"]
            )

        st.divider()

else:

    st.title("Encuentra tus tiendas")

    st.write("""
    Descubre dónde puedes encontrar productos
    de skincare coreano en Lima.
    """)

    st.info("""
    Próximamente encontrarás un directorio de tiendas
    organizado por distritos, con sus direcciones
    y datos de contacto.
    """)

st.divider()

st.markdown(
    "<center>SkinMuse | Discover your skin</center>",
    unsafe_allow_html=True
)

