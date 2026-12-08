
import streamlit as st

st.set_page_config(
    page_title="Simulador Policía Local",
    page_icon="👮",
    layout="centered"
)

st.title("🚔 PREPARADOR POLICÍA LOCAL")
st.subheader("Simulador de supuestos prácticos")

st.markdown("---")

st.header("Supuesto práctico 1")
st.subheader("Hurto en establecimiento comercial")

st.write("""
Una patrulla de Policía Local recibe un aviso
de un establecimiento comercial.

El vigilante de seguridad ha retenido a una
persona que ha abandonado el establecimiento
con artículos sin pagar.

El valor de los artículos asciende a 350 euros.
""")

st.info(
    "Redacta tu actuación policial completa, "
    "desde tu llegada hasta la elaboración de las diligencias."
)

respuesta = st.text_area(
    "Escribe aquí tu intervención policial:",
    height=300,
    placeholder="Comienza a redactar tu actuación..."
)

if st.button("Evaluar mi respuesta", type="primary"):

    if not respuesta.strip():
        st.warning("Primero debes escribir tu respuesta.")

    else:
        texto = respuesta.lower()
        puntuacion = 0

        st.header("Resultado de la evaluación")

        criterios = [
            ("identific", "Identificación", 2),
            ("350", "Valor de los efectos", 2),
            ("diligencias", "Diligencias policiales", 2),
            ("hurto", "Calificación jurídica", 2),
            ("vigilante", "Actuación del vigilante", 2)
        ]

        for palabra, criterio, puntos in criterios:

            if palabra in texto:
                puntuacion += puntos
                st.success(criterio + ": identificado")
            else:
                st.warning(criterio + ": debes mejorarlo")

        st.subheader(
            f"Nota provisional: {puntuacion}/10"
        )

        st.caption(
            "Evaluación experimental por palabras clave. "
            "No constituye una corrección jurídica real."
        )
