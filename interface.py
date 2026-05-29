import streamlit as st
import os

from translator import (
    detectar_idioma,
    traduzir_para_cliente,
    traduzir_para_portugues,
    gerar_aviso
)

from audio import transcrever_audio

# ======================================
# ESTADO
# ======================================

def inicializar_estado():

    if "mensagens" not in st.session_state:
        st.session_state.mensagens = []

    if "ultimo_idioma_cliente" not in st.session_state:
        st.session_state.ultimo_idioma_cliente = "en"

    if "ultimo_audio" not in st.session_state:
        st.session_state.ultimo_audio = ""

# ======================================
# ADICIONAR MENSAGEM
# ======================================

def adicionar_mensagem(
    remetente,
    original,
    traduzida,
    audio=None,
    tipo="texto"
):

    st.session_state.mensagens.append({
        "remetente": remetente,
        "original": original,
        "traduzida": traduzida,
        "audio": audio,
        "tipo": tipo
    })

# ======================================
# CLIENTE
# ======================================

def processar_cliente(texto):

    idioma = detectar_idioma(texto)

    st.session_state.ultimo_idioma_cliente = idioma

    aviso = gerar_aviso(idioma)

    traducao = traduzir_para_portugues(texto)

    mensagem_final = f"{aviso}\n\n{traducao}"

    adicionar_mensagem(
        remetente="Cliente",
        original=texto,
        traduzida=mensagem_final
    )

# ======================================
# HOTEL
# ======================================

def processar_hotel(texto):

    idioma = st.session_state.ultimo_idioma_cliente

    aviso = gerar_aviso(idioma)

    traducao = traduzir_para_cliente(
        texto,
        idioma
    )

    mensagem_final = f"{aviso}\n\n{traducao}"

    adicionar_mensagem(
        remetente="Hotel",
        original=texto,
        traduzida=mensagem_final
    )

# ======================================
# PROCESSAR TEXTO
# ======================================

def processar_texto(modo, texto):

    if modo == "Cliente":
        processar_cliente(texto)

    else:
        processar_hotel(texto)

# ======================================
# PROCESSAR ÁUDIO
# ======================================

def processar_audio(
    modo,
    texto_audio,
    audio_bytes
):

    if modo == "Cliente":

        idioma = detectar_idioma(texto_audio)

        st.session_state.ultimo_idioma_cliente = idioma

        aviso = gerar_aviso(idioma)

        traducao = traduzir_para_portugues(
            texto_audio
        )

        mensagem_final = f"{aviso}\n\n{traducao}"

        adicionar_mensagem(
            remetente="Cliente",
            original=texto_audio,
            traduzida=mensagem_final,
            audio=audio_bytes,
            tipo="audio"
        )

    else:

        idioma = st.session_state.ultimo_idioma_cliente

        aviso = gerar_aviso(idioma)

        traducao = traduzir_para_cliente(
            texto_audio,
            idioma
        )

        mensagem_final = f"{aviso}\n\n{traducao}"

        adicionar_mensagem(
            remetente="Hotel",
            original=texto_audio,
            traduzida=mensagem_final,
            audio=audio_bytes,
            tipo="audio"
        )

# ======================================
# INTERFACE
# ======================================

def iniciar_interface():

    inicializar_estado()

    st.title("Hotel LuxStay")

    modo = st.radio(
        "Modo",
        ["Cliente", "Hotel"],
        horizontal=True
    )

    st.divider()

    # ======================================
    # HISTÓRICO
    # ======================================

    for item in st.session_state.mensagens:

        with st.chat_message(item["remetente"]):

            # ======================================
            # ÁUDIO
            # ======================================

            if item["tipo"] == "audio":

                st.caption("🎤 Mensagem de áudio")

            # ======================================
            # ORIGINAL
            # ======================================

            st.write(item["original"])

            # ======================================
            # TRADUÇÃO
            # ======================================

            st.caption(item["traduzida"])

    # ======================================
    # INPUT TEXTO
    # ======================================

    texto = st.chat_input(
        "Digite uma mensagem..."
    )

    if texto:

        processar_texto(
            modo,
            texto
        )

        st.rerun()

    # ======================================
    # ÁUDIO
    # ======================================

    st.divider()

    arquivo_audio = st.file_uploader(
        "Enviar áudio",
        type=["wav", "mp3", "ogg", "m4a"]
    )

    if arquivo_audio:

        if arquivo_audio.name != st.session_state.ultimo_audio:

            st.session_state.ultimo_audio = arquivo_audio.name

            try:

                with st.spinner(
                    "Transcrevendo áudio..."
                ):

                    audio_bytes = arquivo_audio.read()

                    extensao = os.path.splitext(
                        arquivo_audio.name
                    )[1]

                    texto_audio = transcrever_audio(
                        audio_bytes,
                        extensao
                    )

                processar_audio(
                    modo,
                    texto_audio,
                    audio_bytes
                )

                st.rerun()

            except Exception as e:

                st.error("Erro ao processar áudio")

                st.exception(e)