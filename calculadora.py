import streamlit as st

st.title("calculadora de IMC 🧮 🦅")

altura = st.number_input('informe sua altura:')
peso = st.number_input('infotme o seu peso:')

if st.button('calcular'):
    # O segredo é calcular aqui dentro, quando a altura já não é mais zero
    imc = peso / (altura ** 2)
    
    if imc < 18.5:
        resultado = 'Muito magro'
    elif imc < 25:
        resultado = 'Peso normal'
    elif imc < 30:
        resultado = 'Sobrepeso'
    elif imc < 35:
        resultado = 'Obeso'
    elif imc < 40:
        resultado = 'Obesidade II'
    else:
        resultado = 'Obesidade III'
    
    # Mostra o resultado final
    st.info(resultado)