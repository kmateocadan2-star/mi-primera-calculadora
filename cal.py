
import streamlit as st

st.set_page_config(
    page_title="Mi Calculadora",
    page_icon="🧮",
    layout="centered"
)

st.title("🧮 Mi Calculadora")
st.write("Mi primera aplicación creada con Python")

if "resultado" not in st.session_state:
    st.session_state.resultado = 0

col1, col2 = st.columns(2)

with col1:
    numero1 = st.number_input(
        "Primer número",
        value=0.0
    )

with col2:
    numero2 = st.number_input(
        "Segundo número",
        value=0.0
    )

operacion = st.selectbox(
    "Selecciona una operación",
    ["Sumar (+)", "Restar (-)", "Multiplicar (×)", "Dividir (÷)"]
)

if st.button("Calcular", use_container_width=True):

    if operacion == "Sumar (+)":
        st.session_state.resultado = numero1 + numero2

    elif operacion == "Restar (-)":
        st.session_state.resultado = numero1 - numero2

    elif operacion == "Multiplicar (×)":
        st.session_state.resultado = numero1 * numero2

    elif operacion == "Dividir (÷)":
        if numero2 != 0:
            st.session_state.resultado = numero1 / numero2
        else:
            st.error("No se puede dividir entre cero")

    st.success("¡Cálculo realizado!")

st.divider()

st.subheader("Resultado")

st.title(f"{st.session_state.resultado:g}")

st.caption("Creado por mí con Python ❤️")


