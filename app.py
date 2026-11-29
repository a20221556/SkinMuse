import streamlit as st
from streamlit_option_menu import option_menu
import streamlit.components.v1 as components
import pandas as pd

st.set_page_config(
    page_title="SkinMuse",
    page_icon="🫧",
    layout="wide"
)

productos = pd.read_excel(
    "SKINMUSE - BASE DE DATOS PRODUCTOS.xlsx",
    sheet_name="Base de datos"
)

st.markdown("""
<style>
.stApp {
    background-color: #FFFDFB;
}
h1, h2, h3 {
    color: #7899AD;
}
p {
    color: #555555;
}
.stButton button {
    background-color: #DCECF3;
    color: #496B7D;
    border-radius: 20px;
    border: none;
}
</style>
""", unsafe_allow_html=True)

opciones = option_menu(
    menu_title="SkinMuse",
    options=["Inicio", "Cuestionario", "Productos", "Tiendas"],
    icons=["house-heart", "clipboard-heart", "bag-heart", "geo-alt"],
    menu_icon="stars",
    default_index=0,
    orientation="horizontal"
)

if opciones == "Inicio":

    st.title("SkinMuse")
    st.subheader("Your skin, your muse.")

    st.write("""
    Bienvenida a SkinMuse, tu espacio para descubrir el mundo del skincare coreano.

    Sabemos que cada piel es diferente. Por eso, queremos ayudarte a encontrar
    productos que se adapten a tu tipo de piel y a tus necesidades.

    A través de un breve cuestionario, podrás recibir recomendaciones de productos
    disponibles en nuestra base de datos y explorar diferentes opciones de skincare.
    """)

    st.image(
        "https://images.unsplash.com/photo-1608248543803-ba4f8c70ae0b",
        use_container_width=True
    )

    st.markdown("### Descubre lo que tu piel necesita")
    st.write("""
    Responde nuestro cuestionario, conoce productos de skincare coreano
    y encuentra opciones para complementar tu rutina.
    """)

    if st.button("Comenzar cuestionario"):
        st.session_state["ir_cuestionario"] = True
        st.rerun()

elif opciones == "Cuestionario":

    st.title("Descubre tu piel")
    st.write("Responde las siguientes preguntas para conocer qué productos podrían adaptarse a tus necesidades.")

    tipo_piel = st.selectbox(
        "1. ¿Cuál es tu tipo de piel?",
        ["Selecciona una opción", "Grasa", "Seca", "Mixta", "Normal", "Sensible"]
    )

    necesidad = st.selectbox(
        "2. ¿Qué te gustaría mejorar en tu piel?",
        [
            "Selecciona una opción",
            "Hidratación",
            "Acné e imperfecciones",
            "Manchas y tono desigual",
            "Rojeces y sensibilidad",
            "Textura y poros",
            "Luminosidad"
        ]
    )

    sensibilidad = st.selectbox(
        "3. ¿Cómo describirías la sensibilidad de tu piel?",
        ["Selecciona una opción", "Poco sensible", "Moderadamente sensible", "Muy sensible"]
    )

    categorias = sorted(productos["Categoría"].dropna().astype(str).unique())

    categoria = st.selectbox(
        "4. ¿Qué tipo de producto estás buscando?",
        ["Todas las categorías"] + categorias
    )

    if st.button("Ver mis recomendaciones"):

        if tipo_piel == "Selecciona una opción" or necesidad == "Selecciona una opción" or sensibilidad == "Selecciona una opción":
            st.warning("Por favor, completa todas las preguntas.")

        else:

            resultados = productos.copy()

            if tipo_piel != "Sensible":
                resultados = resultados[
                    resultados["Tipo de piel"].astype(str).str.contains(
                        tipo_piel,
                        case=False,
                        na=False
                    )
                    |
                    resultados["Tipo de piel"].astype(str).str.contains(
                        "todo tipo",
                        case=False,
                        na=False
                    )
                ]

            palabras_clave = {
                "Hidratación": ["hidrat", "ácido hialurónico", "hyaluronic", "ceramida", "glicerina", "pantenol"],
                "Acné e imperfecciones": ["acné", "tea tree", "salicílico", "niacinamida", "centella", "cica"],
                "Manchas y tono desigual": ["manchas", "vitamina c", "niacinamida", "arbutin", "brightening"],
                "Rojeces y sensibilidad": ["centella", "cica", "calmante", "pantenol", "madecassoside"],
                "Textura y poros": ["poros", "exfoliante", "salicílico", "aha", "bha", "niacinamida"],
                "Luminosidad": ["vitamina c", "brightening", "niacinamida", "glow", "arbutin"]
            }

            palabras = palabras_clave[necesidad]

            resultados["informacion"] = (
                resultados["Producto"].fillna("").astype(str) + " " +
                resultados["Ingrediente principal"].fillna("").astype(str) + " " +
                resultados["Modo de uso"].fillna("").astype(str)
            ).str.lower()

            coincidencias = resultados["informacion"].apply(
                lambda texto: any(palabra in texto for palabra in palabras)
            )

            resultados = resultados[coincidencias]

            if categoria != "Todas las categorías":
                resultados = resultados[
                    resultados["Categoría"].astype(str) == categoria
                ]

            st.session_state["recomendaciones"] = resultados
            st.session_state["cuestionario_completado"] = True

            st.success("¡Listo! Estas son las opciones que encontramos para ti.")

            if resultados.empty:
                st.info("No encontramos productos que coincidan con todos tus criterios. Puedes explorar nuestro catálogo completo en la sección Productos.")

            else:

                st.subheader("Tus recomendaciones")

                for indice, producto in resultados.iterrows():

                    st.markdown("---")

                    col1, col2 = st.columns([1, 2])

                    with col1:

                        foto = producto.get("URL directa de la foto del producto")

                        if pd.notna(foto) and str(foto).startswith("http"):
                            st.image(str(foto), use_container_width=True)
                        else:
                            st.write("Imagen no disponible")

                    with col2:

                        st.subheader(producto["Producto"])
                        st.write("**Marca:**", producto["Marca"])
                        st.write("**Categoría:**", producto["Categoría"])
                        st.write("**Tipo de piel:**", producto["Tipo de piel"])
                        st.write("**Ingrediente principal:**", producto["Ingrediente principal"])
                        st.write("**Modo de uso:**", producto["Modo de uso"])
                        st.write("**Formato:**", producto["Formato"])
                        st.write("**Frecuencia sugerida:**", producto["Frecuencia sugerida"])

            st.caption("Las recomendaciones son orientativas y no reemplazan la evaluación de un dermatólogo.")

elif opciones == "Productos":

    st.title("Catálogo de productos")
    st.write("Explora los productos de skincare coreano disponibles en nuestra base de datos.")

    marcas = sorted(productos["Marca"].dropna().astype(str).unique())
    categorias = sorted(productos["Categoría"].dropna().astype(str).unique())
    tipos_piel = sorted(productos["Tipo de piel"].dropna().astype(str).unique())

    col1, col2, col3 = st.columns(3)

    with col1:
        marca_seleccionada = st.selectbox(
            "Filtrar por marca",
            ["Todas las marcas"] + marcas
        )

    with col2:
        categoria_seleccionada = st.selectbox(
            "Filtrar por categoría",
            ["Todas las categorías"] + categorias
        )

    with col3:
        piel_seleccionada = st.selectbox(
            "Filtrar por tipo de piel",
            ["Todos los tipos"] + tipos_piel
        )

    catalogo = productos.copy()

    if marca_seleccionada != "Todas las marcas":
        catalogo = catalogo[
            catalogo["Marca"].astype(str) == marca_seleccionada
        ]

    if categoria_seleccionada != "Todas las categorías":
        catalogo = catalogo[
            catalogo["Categoría"].astype(str) == categoria_seleccionada
        ]

    if piel_seleccionada != "Todos los tipos":
        catalogo = catalogo[
            catalogo["Tipo de piel"].astype(str).str.contains(
                piel_seleccionada,
                case=False,
                na=False
            )
        ]

    st.write("Productos encontrados:", len(catalogo))

    for indice, producto in catalogo.iterrows():

        st.markdown("---")

        col1, col2 = st.columns([1, 2])

        with col1:

            foto = producto.get("URL directa de la foto del producto")

            if pd.notna(foto) and str(foto).startswith("http"):
                st.image(str(foto), use_container_width=True)
            else:
                st.write("Imagen no disponible")

        with col2:

            st.subheader(producto["Producto"])
            st.write("**Marca:**", producto["Marca"])
            st.write("**Categoría:**", producto["Categoría"])
            st.write("**Tipo de piel:**", producto["Tipo de piel"])
            st.write("**Ingrediente principal:**", producto["Ingrediente principal"])
            st.write("**Modo de uso:**", producto["Modo de uso"])
            st.write("**Formato:**", producto["Formato"])
            st.write("**Frecuencia sugerida:**", producto["Frecuencia sugerida"])

elif opciones == "Tiendas":

    st.title("Encuentra tu skincare")
    st.write("Muy pronto podrás descubrir tiendas de skincare coreano en Lima y encontrar dónde comprar tus productos favoritos.")

    st.info("Nuestro directorio de tiendas se encuentra en preparación.")

    st.markdown("### Próximamente")
    st.write("""
    - Tiendas especializadas en skincare coreano.
    - Ubicación por distritos.
    - Información de cada establecimiento.
    - Opciones para encontrar tus productos favoritos.
    """)

