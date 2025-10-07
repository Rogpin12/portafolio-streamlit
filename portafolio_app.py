import streamlit as st

# Configuración de la página
st.set_page_config(page_title="Portafolio de Apps", layout="centered")

# Título principal
st.title("📁 Portafolio de Aplicaciones")

# Nombres de los autores
st.markdown("### 👥 Proyecto realizado por:")
st.markdown("- **⚔️ Roger Agustin Pineda Cienfuegos ⚔️**")
st.markdown("- **🌸 Eva Marjorie Lechuga Cortez 🌸**")

st.markdown("---")

# Introducción
st.markdown("""
Bienvenido a nuestro portafolio de aplicaciones desarrolladas con **Python** y **Streamlit**.  
Cada aplicación fue diseñada para resolver un caso de uso específico, de forma interactiva y práctica.
""")

st.markdown("## 🚀 Aplicaciones disponibles")

# Lista de apps
apps = {
    "🌤️ Clima por Departamento": {
        "archivo": "clima.py",
        "descripcion": "Consulta el clima actual en los departamentos de El Salvador usando la API de OpenWeather."
    },
    "💬 Frases Motivacionales": {
        "archivo": "frases_app.py",
        "descripcion": "Recibe frases inspiradoras aleatorias para mejorar tu día."
    },
    "🧮 Calculadora de IMC": {
        "archivo": "imc_app.py",
        "descripcion": "Calcula tu Índice de Masa Corporal ingresando tu peso y altura."
    },
    "🧬 ¿Qué tipo de Pokémon eres?": {
        "archivo": "pokemon_app.py",
        "descripcion": "Descubre qué tipo de Pokémon eres según tu mes de nacimiento."
    }
}

# Mostrar cada app
for nombre, datos in apps.items():
    st.markdown(f"### {nombre}")
    st.write(datos["descripcion"])
    st.code(f'streamlit run {datos["archivo"]}', language='bash')
    st.markdown("---")

# Footer
st.markdown("🎓 Proyecto académico desarrollado en Visual Studio Code usando Streamlit para la materia de Sistemas Expertos.")