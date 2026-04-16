import os

PAGE_TITLE = "Teoria de Automatas - Guia 002"
LAYOUT = "wide"

# Permite cambiar la URL del backend sin tocar codigo.
API_BASE_URL = os.getenv("FORMAL_LANG_API_URL", "http://localhost:8000")

OPERATIONS = [
    "Generacion de Cadenas",
    "Pertenencia",
    "Union",
    "Concatenacion",
    "Clausura de Kleene",
    "Kleene Plus",
]
