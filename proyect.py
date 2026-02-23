import streamlit as st

# 1. LISTA DE PREGUNTAS (9 preguntas sobre aviones)
preguntas = [
    {"texto": "¿Quiénes volaron el primer avión motorizado en 1903?", "opciones": ["Hermanos Wright", "Santos Dumont", "Hermanos Montgolfier"], "correcta": "Hermanos Wright"},
    {"texto": "¿Cuál es el avión de pasajeros más grande del mundo?", "opciones": ["Boeing 747", "Airbus A380", "Concorde"], "correcta": "Airbus A380"},
    {"texto": "¿Qué fuerza permite que el avión se mantenga en el aire?", "opciones": ["Empuje", "Sustentación", "Gravedad"], "correcta": "Sustentación"},
    {"texto": "¿Qué instrumento indica la altura sobre el nivel del mar?", "opciones": ["Velocímetro", "Altímetro", "Brújula"], "correcta": "Altímetro"},
    {"texto": "¿Cómo se llaman las partes móviles de las alas que ayudan al giro?", "opciones": ["Alerones", "Timón", "Fuselaje"], "correcta": "Alerones"},
    {"texto": "¿Qué gas se usa principalmente en los neumáticos de aviones?", "opciones": ["Oxígeno", "Nitrógeno", "Helio"], "correcta": "Nitrógeno"},
    {"texto": "¿Cuál fue el primer avión comercial supersónico?", "opciones": ["Concorde", "Boeing 777", "Airbus A320"], "correcta": "Concorde"},
    {"texto": "¿Qué parte del avión genera el empuje?", "opciones": ["Las alas", "Los motores", "La cola"], "correcta": "Los motores"},
    {"texto": "¿En qué ciudad se encuentra la sede principal de Airbus?", "opciones": ["Toulouse", "Seattle", "Madrid"], "correcta": "Toulouse"}
]

st.title("✈️ Simulador de Examen Aéreo")

# 2. EL FORMULARIO
with st.form("mi_formulario"):
    respuestas_usuario = []
    
    for i, p in enumerate(preguntas):
        st.markdown(f"**{i+1}. {p['texto']}**")
        # El 'key' es vital para que Streamlit no se confunda
        eleccion = st.radio("Elige una:", p["opciones"], key=f"pregunta_{i}")
        respuestas_usuario.append(eleccion)
        st.write("---")

    # Botón de envío
    enviado = st.form_submit_button("Finalizar y ver nota")

# 3. LA CORRECCIÓN (Se ejecuta al pulsar el botón)
if enviado:
    aciertos = 0
    for i in range(len(preguntas)):
        if respuestas_usuario[i] == preguntas[i]["correcta"]:
            aciertos += 1
    
    # Cálculo de nota sobre 10
    nota = (aciertos / len(preguntas)) * 10
    
    # --- AQUÍ SE MUESTRA LA NOTA ---
    st.header("📋 Resultados del Vuelo")
    
    # Usamos columnas para que se vea más profesional
    col1, col2 = st.columns(2)
    col1.metric("Aciertos", f"{aciertos} / 9")
    col2.metric("Nota Final", f"{nota:.1f} / 10")

    if nota >= 5:
        st.success(f"¡Apto para el vuelo! Tu nota es un {nota:.1f}")
        st.balloons()
    else:
        st.error(f"Vuelo cancelado. Tu nota es un {nota:.1f}. ¡Necesitas más práctica!")
