import streamlit as st

st.title("🧮 Calculadora de IMC")

peso = st.number_input("Ingrese su peso en kilogramos (kg):", min_value=1.0, step=0.1)
altura = st.number_input("Ingrese su altura en metros (m):", min_value=0.5, step=0.01)

if st.button("Calcular IMC"):
    if peso <= 0 or altura <= 0:
        st.warning("Por favor ingrese valores positivos.")
    else:
        imc = peso / (altura ** 2)
        st.write(f"Tu IMC es: {imc:.2f}")

        if imc < 18.5:
            st.info("Estás en bajo peso.")
        elif 18.5 <= imc < 25:
            st.success("Tu peso es normal.")
        elif 25 <= imc < 30:
            st.warning("Tienes sobrepeso.")
        else:
            st.error("Tienes obesidad.")