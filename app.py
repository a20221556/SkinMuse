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

