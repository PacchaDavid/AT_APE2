from typing import Any, Dict, List

import streamlit as st


def parse_csv_list(raw_value: str) -> List[str]:
    # Normaliza entradas tipo "a, b, c" y elimina elementos vacios.
    return [item.strip() for item in raw_value.split(",") if item.strip()]


def display_result(data: Dict[str, Any]) -> None:
    st.subheader("Resultado")

    if "result" in data:
        values = data["result"]
        st.write(f"Elementos: {values}")
        if isinstance(values, list):
            st.info(f"Total de elementos: {len(values)}")
        if "count" in data:
            st.caption(f"Count reportado por API: {data['count']}")
        return

    if "is_member" in data:
        status = "Pertenece" if data["is_member"] else "No pertenece"
        st.metric("Resultado de Pertenencia", status)
        return

    st.warning("La respuesta no tiene el formato esperado.")


def display_error(error_message: str) -> None:
    st.error(error_message)
