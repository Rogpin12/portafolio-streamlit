import streamlit as st
import requests


st.title("🌤️ Clima en los departamentos de El Salvador")


departamento = st.text_input("🗺️ Escriba el nombre del departamento (ej. San Salvador)")


API_KEY = "0a817df4b1249403acd6f2e124582406"


if st.button("🔍 Ver clima"):
    if departamento:
       
        url = f"https://api.openweathermap.org/data/2.5/weather?q={departamento},SV&appid={API_KEY}&units=metric&lang=es"
        response = requests.get(url)
        data = response.json()

        # Si la solicitud fue exitosa
        if response.status_code == 200:
            info = {
                "📍 Ciudad": data["name"],
                "🌡️ Temperatura": f"{data['main']['temp']} °C",
                "💧 Humedad": f"{data['main']['humidity']}%",
                "🌥️ Descripción": data["weather"][0]["description"].capitalize(),
                "💨 Viento": f"{data['wind']['speed']} km/h",
                "🌍 País": data["sys"]["country"]
            }

            st.success("Información actual del clima:")
            for clave, valor in info.items():
                st.write(f"**{clave}:** {valor}")
        else:
            st.error("❌ No se pudo obtener el clima. Verifique el nombre del departamento o intente más tarde.")
    else:
        st.warning("⚠️ Por favor, escriba un departamento.")