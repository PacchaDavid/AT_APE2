import streamlit as st

from application.language_use_cases import LanguageUseCases
from config import API_BASE_URL, LAYOUT, OPERATIONS, PAGE_TITLE
from infrastructure.http_client import ApiClient
from presentation.views import render_operation


def main() -> None:
    st.set_page_config(page_title=PAGE_TITLE, layout=LAYOUT)
    st.title("Simulador de Lenguajes Formales")
    st.sidebar.header("Configuracion de Operaciones")

    selected_operation = st.sidebar.selectbox(
        "Seleccione la operacion:",
        OPERATIONS,
    )

    # Composicion de dependencias (entrypoint).
    api_client = ApiClient(API_BASE_URL)
    use_cases = LanguageUseCases(api_client)

    render_operation(selected_operation, use_cases)


if __name__ == "__main__":
    main()