import streamlit as st

from application.language_use_cases import LanguageUseCases
from infrastructure.http_client import ApiClientError
from presentation.components import display_error, display_result, parse_csv_list


def render_operation(option: str, use_cases: LanguageUseCases) -> None:
    if option == "Generacion de Cadenas":
        _render_generate_strings(use_cases)
    elif option == "Pertenencia":
        _render_membership(use_cases)
    elif option == "Union":
        _render_union(use_cases)
    elif option == "Concatenacion":
        _render_concatenation(use_cases)
    elif option == "Clausura de Kleene":
        _render_kleene_star(use_cases)
    elif option == "Kleene Plus":
        _render_kleene_plus(use_cases)


def _render_generate_strings(use_cases: LanguageUseCases) -> None:
    st.header("Generar cadenas Sigma* hasta longitud n")
    alphabet_raw = st.text_input("Alfabeto (separado por comas)", "a,b")
    max_len = st.number_input("Longitud maxima (n)", min_value=0, max_value=8, value=2)

    if st.button("Generar"):
        alphabet = parse_csv_list(alphabet_raw)
        if not alphabet:
            display_error("El alfabeto no puede estar vacio.")
            return
        _safe_call(lambda: use_cases.generate_strings(alphabet, int(max_len)))


def _render_membership(use_cases: LanguageUseCases) -> None:
    st.header("Verificar pertenencia de una cadena")
    chain = st.text_input("Cadena", "ab")
    language_raw = st.text_input("Lenguaje L (separado por comas)", "a,ab,b")

    if st.button("Verificar pertenencia"):
        language = parse_csv_list(language_raw)
        _safe_call(lambda: use_cases.membership(chain, language))


def _render_union(use_cases: LanguageUseCases) -> None:
    st.header("Union de lenguajes L1 U L2")
    l1_raw = st.text_input("Lenguaje L1", "a,b")
    l2_raw = st.text_input("Lenguaje L2", "b,c")

    if st.button("Calcular union"):
        l1 = parse_csv_list(l1_raw)
        l2 = parse_csv_list(l2_raw)
        _safe_call(lambda: use_cases.union(l1, l2))


def _render_concatenation(use_cases: LanguageUseCases) -> None:
    st.header("Concatenar L1 y L2")
    l1_raw = st.text_input("Lenguaje L1", "a,b")
    l2_raw = st.text_input("Lenguaje L2", "0,1")

    if st.button("Concatenar"):
        l1 = parse_csv_list(l1_raw)
        l2 = parse_csv_list(l2_raw)
        _safe_call(lambda: use_cases.concatenate(l1, l2))


def _render_kleene_star(use_cases: LanguageUseCases) -> None:
    st.header("Construir L* (cero o mas repeticiones)")
    language_raw = st.text_input("Lenguaje L", "a,b")
    max_iter = st.number_input("Iteraciones maximas", min_value=1, max_value=8, value=3)

    if st.button("Calcular L*"):
        language = parse_csv_list(language_raw)
        _safe_call(lambda: use_cases.kleene_star(language, int(max_iter)))


def _render_kleene_plus(use_cases: LanguageUseCases) -> None:
    st.header("Construir L+ (una o mas repeticiones)")
    language_raw = st.text_input("Lenguaje L", "a,b")
    max_iter = st.number_input("Iteraciones maximas para L+", min_value=1, max_value=8, value=3)

    if st.button("Calcular L+"):
        language = parse_csv_list(language_raw)
        _safe_call(lambda: use_cases.kleene_plus(language, int(max_iter)))


def _safe_call(action) -> None:
    # Centraliza manejo de errores para que los formularios sean simples.
    try:
        response = action()
        display_result(response)
    except ApiClientError as error:
        display_error(str(error))
