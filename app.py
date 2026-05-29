import streamlit as st

# ======================================
# CONFIGURAÇÃO
# ======================================

st.set_page_config(
    page_title="Hotel LuxStay",
    page_icon="🏨",
    layout="centered"
)

# ======================================
# APP
# ======================================

try:

    from interface import iniciar_interface

    iniciar_interface()

except Exception as e:

    st.error("ERRO DETALHADO:")
    
    st.write(type(e))

    st.write(str(e))

    st.exception(e)