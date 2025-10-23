import streamlit as st
import re, time
from google import genai
import asistente_web_data as pydata

def get_the_answer(system_prompt, user_prompt,
                        model, temperatura,
                        top_p, max_output_words,
                        api_key):
    
    try:
        start = time.time()

        # Define los parámetros de generación
        #    "top_k": 40,                        # Limita las opciones de palabras a las K más probables.
        #    "max_output_tokens": max_output     # Límite de tokens en la respuesta.

        generation_config = {
            "temperature": temperatura,          # Alto: Más creativo. Bajo: Más enfocado y determinista.
            "top_p": top_p                       # Controla qué tan probable es la selección de palabras.
            
        }

        client = genai.Client(api_key=api_key)

        # Llama a la API de generación
        response = client.models.generate_content(
            model='gemini-2.5-flash',
            contents=system_prompt + " " + user_prompt,
            config=generation_config
        )

        end = time.time()
        segundos = end - start
        minutos = int(segundos // 60)
        segundos_restantes = int(segundos % 60)

        with st.expander("Historial de Chat"):
            
            st.write(f"**Pregunta :** {st.session_state.PREVIOUS_QUESTION1}")
            st.write(f"**Respuesta:** {st.session_state.PREVIOUS_ANSWER1}")
            st.write("---")
            st.write(f"**Pregunta :** {st.session_state.PREVIOUS_QUESTION2}")
            st.write(f"**Respuesta:** {st.session_state.PREVIOUS_ANSWER2}")
            
            # st.write(system_prompt)

        # with st.expander("Ver prompts de usuario"):
        #    st.write(user_prompt)

        # with st.expander("Ver configuración del modelo"):
        #    st.write(generation_config)

        texto = response.text
        if not texto:
            texto = "No tengo respuestas en estos momentos..."

    except Exception as e:
        st.write(f"❌ Error: {e.args[0]}")

    return texto, minutos, segundos_restantes
