import streamlit as st
import requests, os
import datetime, random
from PIL import Image
import asistente_web_data as pydata
import huggingface_llms as hllm

VERSION = "1.1.17"

def read_the_tokens():

    var_os = "MRPYTHON_TOKENS"
    tokens = []
    try:
        if var_os in st.secrets:
            tokens = st.secrets["MRPYTHON_TOKENS"]

        else:
            raise ValueError(f"⛔ Atención: No se encontró la variable de entorno {var_os}. Comunicate con tu Mentor.")
    except Exception as e:
        print(e.args[0])
        exit()

    token_list = list(tokens)

    # De los tokens que haya, selecciona uno al azar
    pos_token = random.randint(0, len(token_list)-1)

    return token_list[pos_token]

# -------------------------
API_KEY = read_the_tokens()
TEMPERATURA = 0.5
TOP_P = 0.6
MAX_OUTPUT_WORDS = 100
#--------------------------

# Inicializa la lista en st.session_state si no existe
if "LISTA_CONSULTAS" not in st.session_state:
    st.session_state.LISTA_CONSULTAS = []

if "PREVIOUS_QUESTION1" not in st.session_state:
    st.session_state.PREVIOUS_QUESTION1 = "Ninguna"

if "PREVIOUS_QUESTION2" not in st.session_state:
    st.session_state.PREVIOUS_QUESTION2 = "Ninguna"

if "PREVIOUS_ANSWER1" not in st.session_state:
    st.session_state.PREVIOUS_ANSWER1 = "Ninguna"

if "PREVIOUS_ANSWER2" not in st.session_state:
    st.session_state.PREVIOUS_ANSWER2 = "Ninguna"

if "PREVIOUS_ANSWER3" not in st.session_state:
    st.session_state.PREVIOUS_ANSWER3 = "Ninguna"

if 'llm_temperature' not in st.session_state:
    st.session_state.llm_temperature = TEMPERATURA

if 'top_p' not in st.session_state:
    st.session_state.top_p = TOP_P

if 'max_output_words' not in st.session_state:
    st.session_state.max_output_words = MAX_OUTPUT_WORDS

# Lista de opciones para la lista desplegable
opciones = ["Principiante", "Básico", "Intermedio", "Avanzado"]


def swap_answers(generated_text):
    # Inversión de respuestas previas
    # la última respuesta se convierte en previous_answer1,
    # y las anteriores se desplazan.
    st.session_state.PREVIOUS_ANSWER3 = st.session_state.PREVIOUS_ANSWER2
    st.session_state.PREVIOUS_ANSWER2 = st.session_state.PREVIOUS_ANSWER1
    st.session_state.PREVIOUS_ANSWER1 = generated_text


def swap_question(prompt):
    # Almacenamiento del prompt
    # la pregunta actual se convierte en previous_question1, y la anterior se desplaza.
    st.session_state.PREVIOUS_QUESTION2 = st.session_state.PREVIOUS_QUESTION1 
    st.session_state.PREVIOUS_QUESTION1 = prompt


def descargar_consultas(contenido):
    if st.download_button(
        label="Descargar consultas ",
        data=contenido,
        file_name=f"Consultas_MrPython_{datetime.datetime.now().strftime('%Y%m%d_%H%M%S')}.txt",
        mime="text/plain",
        ):
        st.success("¡Descarga completada!")


def generar_texto(prompt):

    global API_KEY

    # "context" Esto puede incluir detalles sobre el usuario, la situación, el historial de la conversación \
    # o cualquier otro dato que ayude al Modelo a comprender mejor el contexto.

    # "examples" Esta clave es muy útil para proporcionar ejemplos de cómo deseas que el Modelo responda. Al mostrarle \
    # ejemplos, le das una idea clara del formato, el estilo y el contenido esperado.

    # "context": THE_CONTEXT, \
    # "examples": THE_ANSWERS, \
    # "role": THE_ROL, \

    THE_ROL = pydata.get_the_rol(opcion_seleccionada)

    THE_QUESTION = f"###La pregunta previa que te hicieron fué: {st.session_state.PREVIOUS_QUESTION1}"
    THE_QUESTION += f" y la pregunta anterior a esa fue: {st.session_state.PREVIOUS_QUESTION2}###"

    THE_ANSWERS = f"Tu ultima respuesta al usuario fué: {st.session_state.PREVIOUS_ANSWER1}### "
    THE_ANSWERS += f"y tu respuesta anterior a la ultima fué: {st.session_state.PREVIOUS_ANSWER2}###" 
    THE_ANSWERS += f"y tu antepenultima respuesta fué: {st.session_state.PREVIOUS_ANSWER3}###" 
    
    PRE_PROMPT = "El usuario te pregunta ahora lo siguiente: " 

    THE_TEXT = "Asume el rol de " + THE_ROL + "---" + \
        PRE_PROMPT + prompt + "---"
    
    try:

        system_prompt = f"|||CONTEXTO|||\n{THE_QUESTION} {THE_ANSWERS}|||\n\n"
        user_prompt = f"|||INSTRUCCIÓN|||\n{THE_TEXT}|||"

        respuesta, minutos, segundos = hllm.get_the_answer(system_prompt, user_prompt, 
                                                           "<Modelo Gemini utilizado en esta versión>", 
                                                           st.session_state.llm_temperature, 
                                                           st.session_state.top_p, 
                                                           st.session_state.max_output_words, 
                                                           API_KEY)

        swap_question(prompt)
        swap_answers(respuesta)
        return respuesta, minutos, segundos

    except Exception as e:
        st.error(e.args[0])
        return None, None, None
    

col1, col2 = st.columns([3.4,1])

with col1:
    st.write("👨‍🎓 Introducción a Python - Trabajo Práctico Polo IT")

with col2:
    # Cargar la imagen
    ruta_script = os.path.dirname(os.path.abspath(__file__))
    imagen = Image.open(ruta_script + "/PoloITBuenosAires.png")
    st.image(imagen, caption="", width=100, use_container_width=True)

col1, col2 = st.columns([3.4,1])
with col1:
    # 🤖
    st.title("🤖 Mr. Python")  # Título de la aplicación

col1, col2 = st.columns([3.4,1])
with col1:
    texto = f"Asistente de programación en Python - Versión {VERSION} by PoloIT®"
    st.markdown(f"`{texto}`")

with col2:
    the_help = """
            **Python** es un lenguaje de programación de alto nivel, interpretado y de propósito general.\n\n
            Fue creado por Guido van Rossum en 1992. Es conocido por su legibilidad y simplicidad, lo que lo convierte en una excelente opción para 
            principiantes y expertos por igual. **Python**, con una cuota del mercado en 2025 del **23,28%**, ha experimentado 
            un crecimiento de casi un **10%** con respecto al año anterior. Su versatilidad en áreas como desarrollo web, ciencia de datos, 
            inteligencia artificial y automatización *lo mantiene en la cima de la popularidad*.
            """
    # 🐍 🛠️ 🗨 🖐🏻
    st.button("🐍 Sobre Python", key="acerca_de", width="stretch",\
              help=the_help)

with st.sidebar:
        
    st.title('⚙️ OPCIONES')

    st.subheader('Ingresá la siguiente información')

    # Crea la lista desplegable
    opcion_seleccionada = st.selectbox("Cuál es tu nivel en programación?", opciones)
    
    st.markdown('<p class="custom-text">Indica por favor tu nivel de conocimientos en Python o en algún otro lenguaje. \
                 Esto permitirá que el asistente pueda adaptar sus respuestas.</p>', unsafe_allow_html=True)

    st.markdown('<p class="custom-text">Además, cada nivel se corresponde con el módulo que estes cursando. \
                 Eres Principiante en la Semana 1 y Avanzado en la Semana 4.</p>', unsafe_allow_html=True)

    st.markdown(
        """
        <style>
        .custom-text {
            font-size: 11px !important;
            font-family: sans-serif;
            color: grey;
        }
        </style>
        """,
        unsafe_allow_html=True,
    )

    st.session_state.llm_temperature = st.slider(
        "Temperatura del Modelo (0.0 to 1.0)",
        min_value=0.0, max_value=1.0, value=st.session_state.llm_temperature, step=0.1,
        key="llm_temperature_sidebar"
    )

    st.markdown('<p class="custom-text">Valores cercanos a cero da respuestas mas fácticas y certeras. \
                    En cambio valores más cercanos a uno posibilitan mayor creatividad.</p>', unsafe_allow_html=True)

    st.session_state.top_p = st.slider(
        "Top P (0.0 to 1.0)",
        min_value=0.0, max_value=1.0, value=st.session_state.top_p, step=0.1,
        key="llm_topp_sidebar"
    )

    st.markdown('<p class="custom-text">Un Top_P bajo (ej. 0.3) significa que el modelo solo considerará las palabras más probables cuyo total acumulado sea igual \
                    o menor al valor, logrando respuestas más coherentes y predecibles. Un Top_P alto (ej. 0.9 o 1) incluye \
                    palabras menos probables, aumentando la creatividad y diversidad, pero pudiendo disminuir la coherencia.</p>', 
                    unsafe_allow_html=True)


    st.session_state.max_output_words = st.slider(
        "Máxima cantidad de palabras (salida)",
        min_value=100, max_value=1000, value=st.session_state.max_output_words, step=100,
        key="llm_max_output_sidebar"
    )

    st.markdown('<p class="custom-text">Define el número máximo de palabras que el modelo puede generar como respuesta en una \
                    sola ejecución o inferencia. NOTA: El parámetro  real que se utiliza en los LLMs es el MAX_OUTPUT_TOKENS</p>', 
                    unsafe_allow_html=True)


#  Ya no se verifica si hay Internet (desde vs. 1.1.7)
#  if not check_internet():
if False:
    st.write("ATENCIÓN: No está conectado a Internet. Será dificil que podamos trabajar juntos 😭")

else:

    prompt = st.text_area("Ingresá aquí tu consulta", \
                          height=80, key="the_text", \
                          help="Una vez escrita tu consulta, puedes pulsar la tecla [Tab]\n\npara acceder más rápido al botón  [ Quiero saber ]")  # Área de texto para el prompt
    
    #   Verificar. No funciona:
    #   seleccionar_texto_on_focus("the_text")
    
    col1, col2 = st.columns([12, 1])

    question = True
    texto_generado = None
    with col1:
        if st.button("Quiero saber"):  # Botón para generar el texto
            if prompt and prompt.strip() != "":
                with st.spinner("Generando la respuesta..."):  # Muestra un spinner mientras se genera el texto
                    texto_generado, minutos, segundos = generar_texto(prompt)
                    if texto_generado == None:
                        st.error(f"⛔ Atención: Ocurrió un error analizando tu consulta. Por favor intenta (haz click) otra vez.")
            else:
                question = False
    
    if not question:
        st.warning("Por favor, ingresa una consulta.")  # Muestra una advertencia si no hay prompt

    # Crea el botón de descarga directamente en la pantalla
    with col2:
        #st.write(st.session_state.LISTA_CONSULTAS)
        if st.download_button(
            label="📂",
            help="Descarga el historial de consultas desde la última sesión abierta",
            data="".join(st.session_state.LISTA_CONSULTAS),
            disabled = (texto_generado == ""), 
            file_name=f"Consultas_MrPython_{datetime.datetime.now().strftime('%Y%m%d_%H%M%S')}.txt",
            mime="text/plain",):
                pass
                # st.success("¡Descarga completada!")

    if texto_generado:
        st.write(texto_generado, unsafe_allow_html = True)  # Muestra el texto generado
        st.write("---")
        st.write(f"\n⏱️ Tiempo de respuesta: {minutos}' {segundos}\"")

        texto_generado = texto_generado.replace("```python","").replace("`","").replace("**","").replace("\n\n","\n")
        contenido_de_consultas = f"CONSULTA: {prompt}\n\nRESPUESTA: {texto_generado}\n\n"
        st.session_state.LISTA_CONSULTAS.append(contenido_de_consultas)
        texto_generado = None

    st.code("Polo IT Buenos Aires: Equipo 7 - Octubre 2025 || Powered by Python 3 & Streamlit")

    # ancho_page = st.container().width
    texto = "Mentoría: Marcelo Vecchio  |  Desarrollo: Roxana Armoa y Alejandro Elías"

    st.markdown(f"`{texto}`")