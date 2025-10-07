import streamlit as st

st.title("🔮 ¿Qué tipo de Pokémon eres según tu mes de nacimiento?")

# Diccionario de tipos por mes
tipos_pokemon = {
    "Enero": "🔥 Tipo Fuego - Apasionado, fuerte y líder nato.",
    "Febrero": "❄️ Tipo Hielo - Frío por fuera, cálido por dentro.",
    "Marzo": "💧 Tipo Agua - Flexible, calmado y empático.",
    "Abril": "⚡ Tipo Eléctrico - Energético, impulsivo y brillante.",
    "Mayo": "🌱 Tipo Planta - Paciente, confiable y con los pies en la tierra.",
    "Junio": "🌪️ Tipo Volador - Libre, curioso y soñador.",
    "Julio": "💪 Tipo Lucha - Valiente, leal y con espíritu de superación.",
    "Agosto": "🐉 Tipo Dragón - Poderoso, ambicioso y noble.",
    "Septiembre": "🪨 Tipo Roca - Firme, estable y resistente.",
    "Octubre": "👻 Tipo Fantasma - Misterioso, creativo y profundo.",
    "Noviembre": "🧠 Tipo Psíquico - Inteligente, intuitivo y analítico.",
    "Diciembre": "🧊 Tipo Acero - Duro por fuera, protector por naturaleza."
}

# Lista de meses
meses = list(tipos_pokemon.keys())

# Selección del mes
mes = st.selectbox("Selecciona tu mes de nacimiento:", meses)

# Mostrar tipo
if st.button("Descubrir mi tipo de Pokémon"):
    tipo = tipos_pokemon[mes]
    st.success(f"✨ Según tu mes de nacimiento ({mes}), eres: {tipo}")