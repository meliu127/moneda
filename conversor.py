import streamlit as st

st.title("Conversor de Lempiras a Dolares")

lempiras = st.number_input("Ingrese la cantidad de lempiras", min_value=0.0)

if st.button("Procesar"):
    dolares = lempiras / 26.00
    st.write(f"El equivalente en dolares es: ${dolares:.2f}")
