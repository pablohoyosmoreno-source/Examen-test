import streamlit as st

# 1. EL ARCHIVADOR (9 preguntas sobre aviones)
preguntas = [
    {"texto": "¿Quiénes volaron el primer avión motorizado en 1903?", "opciones": ["No sabe / No contesta", "Hermanos Wright", "Santos Dumont", "Hermanos Montgolfier"], "correcta": "Hermanos Wright"},
    {"texto": "¿Cuál es el avión de pasajeros más grande del mundo?", "opciones": ["No sabe / No contesta", "Boeing 747", "Airbus A380", "Concorde"], "correcta": "Airbus A380"},
    {"texto": "¿Qué fuerza permite que el avión se mantenga en el aire?", "opciones": ["No sabe / No contesta", "Empuje", "Sustentación", "Gravedad"], "correcta": "Sustentación"},
    {"texto": "¿Qué instrumento indica la altura sobre el nivel del mar?", "opciones": ["No sabe / No contesta", "Velocímetro", "Altímetro", "Brújula"], "correcta": "Altímetro"},
    {"texto": "¿Cómo se llaman las partes móviles de las alas que ayudan al giro?", "opciones": ["No sabe / No contesta", "Alerones", "Timón", "Fuselaje"], "correcta": "Alerones"},
    {"texto": "¿Qué gas se usa principalmente en los neumáticos de aviones?", "opciones": ["No sabe / No contesta", "Oxígeno", "Nitrógeno", "Helio"], "correcta": "Nitrógeno"},
    {"texto": "¿Cuál fue el primer avión comercial supersónico?", "opciones": ["No sabe / No contesta", "Concorde", "Boeing 777", "Airbus A320"], "correcta": "Concorde"},
    {"texto": "¿Qué parte del avión genera el empuje?", "opciones": ["No sabe / No contesta", "Las alas", "Los motores", "La cola"], "correcta": "Los motores"},
    {"texto": "¿En qué ciudad se encuentra la sede principal de Airbus?", "opciones": ["No sabe / No contesta", "Toulouse", "Seattle", "Madrid"], "correcta": "Toulouse"}
]

st.title("✈️ Academia de Vuelo: Examen Teórico")
st.write("Bienvenido, cadete. Recuerda que en aviación, un error puede ser fatal. ¡Lee bien!")

# --- Bloque de Reglas ---
with st.expander("Reglas del Examen"):
    st.markdown("""
    * **Acierto:** +1.11 puntos.
    * **Fallo:** -0.5 puntos.
    * **No sabe / No contesta:** 0 puntos.
    """)

# 2. EL FORMULARIO
with st.form("examen_piloto"):
    respuestas_usuario = []
    
    for i, p in enumerate(preguntas):
        st.markdown(f"### {i+1}. {p['texto']}")
        # La opción neutra es la primera por defecto
        eleccion = st.radio("Respuesta:", p["opciones"], key=f"pregunta_{i}")
        respuestas_usuario.append(eleccion)
        st.write("---")

    boton_enviar = st.form_submit_button("Finalizar y aterrizar")

# 3. PROCESAMIENTO Y TABS
if boton_enviar:
    aciertos = 0
    fallos = 0
    ns_nc = 0
    informe_md = "## 📋 Desglose del Examen\n\n"

    for i in range(len(preguntas)):
        usuario = respuestas_usuario[i]
        correcta = preguntas[i]["correcta"]
        texto_pregunta = preguntas[i]["texto"]

        if usuario == correcta:
            aciertos += 1
            informe_md += f"**{i+1}. {texto_pregunta}**\n- ✅ **Resultado:** Correcto\n- **Tu respuesta:** {usuario}\n\n"
        elif usuario == "No sabe / No contesta":
            ns_nc += 1
            informe_md += f"**{i+1}. {texto_pregunta}**\n- ⚪ **Resultado:** No contestada\n- **Respuesta correcta:** {correcta}\n\n"
        else:
            fallos += 1
            informe_md += f"**{i+1}. {texto_pregunta}**\n- ❌ **Resultado:** Incorrecto (Resta puntos)\n- **Tu respuesta:** {usuario}\n- **Respuesta correcta:** {correcta}\n\n"

    # Cálculo de nota (sobre 10)
    puntos_totales = aciertos - (fallos * 0.5)
    nota_final = max(0, (puntos_totales / len(preguntas)) * 10)

    # CREACIÓN DE TABS
    tab_resumen, tab_detalles = st.tabs(["📊 Resumen de Nota", "📝 Informe Detallado"])

    with tab_resumen:
        st.header(f"Nota Final: {nota_final:.2f} / 10")
        
        col1, col2, col3 = st.columns(3)
        col1.metric("Aciertos ✅", aciertos)
        col2.metric("Fallos ❌", fallos, delta="-0.5", delta_color="inverse")
        col3.metric("NS/NC ⚪", ns_nc)

        st.divider()
        if nota_final >= 5:
            st.success("¡Apto! Tienes permiso para despegar.")
            st.balloons()
        else:
            st.error("No apto. La torre de control te obliga a volver a estudiar.")

    with tab_detalles:
        st.markdown(informe_md)
