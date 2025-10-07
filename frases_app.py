import streamlit as st
import random

st.title("💡 Frases Motivacionales")

frases = [
    "El éxito es la suma de pequeños esfuerzos repetidos día tras día.",
    "No sueñes tu vida, vive tu sueño.",
    "La única manera de hacer un gran trabajo es amar lo que haces.",
    "Cree en ti y todo será posible.",
    "El fracaso es solo la oportunidad para comenzar de nuevo con más inteligencia.",
    "No cuentes los días, haz que los días cuenten.",
]

if st.button("Mostrar frase"):
    frase = random.choice(frases)
    st.write(f"> {frase}")