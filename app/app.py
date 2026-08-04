import logging
from pathlib import Path

import streamlit as st

from src.services.chat import ChatService


Path("data").mkdir(exist_ok=True)
logging.basicConfig(
    filename="data/jurisia.log",
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(name)s: %(message)s",
)
logger = logging.getLogger(__name__)

st.set_page_config(
    page_title="Juris.IA",
    page_icon="⚖️",
    layout="centered",
)

st.markdown(
    """
    <style>
    .block-container { max-width: 920px; padding-top: 2rem; }
    [data-testid="stChatMessage"] {
        border-radius: 8px;
    }
    </style>
    """,
    unsafe_allow_html=True,
)


@st.cache_resource(show_spinner=False)
def get_chat_service() -> ChatService:
    # Mantém o modelo BGE-M3 carregado entre as mensagens da sessão.
    return ChatService()


def render_sources(sources: list) -> None:
    if not sources:
        return

    # Fontes compactas: metadados visíveis e trecho sob demanda.
    st.markdown("#### Fontes")
    for index, source in enumerate(sources, start=1):
        similarity = source.similaridade * 100
        with st.container(border=True):
            title, action = st.columns([4, 1])
            with title:
                st.markdown(f"**[{index}] Processo {source.numero_processo}**")
                st.caption(
                    f"{source.tribunal} · {source.orgao_julgador} · "
                    f"{source.data_julgamento:%d/%m/%Y}"
                )
            with action:
                st.link_button(
                    "TJDFT",
                    source.url,
                    icon=":material/open_in_new:",
                    use_container_width=True,
                )

            st.caption(
                f"Relator: {source.relator} · Relevância semântica: {similarity:.1f}%"
            )
            with st.popover("Ver trecho utilizado"):
                st.write(source.texto)


def main() -> None:
    st.title("Juris.IA")
    st.write(
        "Assistente inteligente de pesquisa jurisprudencial que encontra decisões relevantes e gera respostas fundamentadas em fontes jurídicas confiáveis."
    )

    if "messages" not in st.session_state:
        st.session_state.messages = []

    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])
            if message.get("sources"):
                render_sources(message["sources"])

    question = st.chat_input()
    if not question:
        return

    st.session_state.messages.append({"role": "user", "content": question})
    with st.chat_message("user"):
        st.markdown(question)

    with st.chat_message("assistant"):
        try:
            with st.spinner():
                response = get_chat_service().ask_with_sources(question)
            st.markdown(response.answer)
            render_sources(response.sources)
            st.session_state.messages.append(
                {
                    "role": "assistant",
                    "content": response.answer,
                    "sources": response.sources,
                }
            )
        except Exception:
            logger.exception("Falha ao processar consulta no Juris.IA")
            st.error(
                "Não foi possível concluir a consulta. Tente novamente mais tarde "
                # "e a configuração de GROQ_API_KEY."
            )

    st.caption(
        "O Juris.IA apoia pesquisas e não substitui a análise de um profissional."
    )


if __name__ == "__main__":
    main()
