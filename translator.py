from langchain_groq import ChatGroq
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
import os

from config import MODEL_NAME, GROQ_API_KEY

# ======================================
# MODELO
# ======================================

os.environ["GROQ_API_KEY"] = GROQ_API_KEY

llm = ChatGroq(
    model=MODEL_NAME,
    temperature=0
)

parser = StrOutputParser()

# ======================================
# PROMPTS
# ======================================

prompt_detectar = PromptTemplate.from_template("""
Detecte o idioma do texto abaixo.

Responda SOMENTE com o código do idioma.

Texto:
{texto}
""")

prompt_traduzir_pt = PromptTemplate.from_template("""
Traduza o texto abaixo para português.

REGRAS:
- Responda SOMENTE com a tradução
- Não explique
- Não converse

Texto:
{texto}
""")

prompt_traduzir_cliente = PromptTemplate.from_template("""
Traduza o texto abaixo para o idioma {idioma}.

REGRAS:
- Responda SOMENTE com a tradução
- Não explique
- Não converse

Texto:
{texto}
""")

# ======================================
# CHAINS
# ======================================

chain_detectar = prompt_detectar | llm | parser

chain_pt = prompt_traduzir_pt | llm | parser

chain_cliente = prompt_traduzir_cliente | llm | parser

# ======================================
# FUNÇÕES
# ======================================

def detectar_idioma(texto):

    return chain_detectar.invoke({
        "texto": texto
    }).strip()

def traduzir_para_portugues(texto):

    return chain_pt.invoke({
        "texto": texto
    }).strip()

def traduzir_para_cliente(texto, idioma):

    return chain_cliente.invoke({
        "texto": texto,
        "idioma": idioma
    }).strip()

def gerar_aviso(idioma):

    return traduzir_para_cliente(
        "[Mensagem traduzida automaticamente]",
        idioma
    )