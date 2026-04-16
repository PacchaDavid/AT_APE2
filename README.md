# TA_ape2

Proyecto de teoria de automatas con backend en FastAPI y frontend en Streamlit para simular operaciones de lenguajes formales.

## Arquitectura tecnica

El repositorio tiene dos aplicaciones:

- `backend`: API REST con la logica de operaciones sobre lenguajes.
- `frontend`: cliente Streamlit reorganizado con arquitectura limpia.

### Frontend (arquitectura limpia)

Se separaron responsabilidades en capas:

- `frontend/app.py`: punto de entrada y composicion de dependencias.
- `frontend/config.py`: configuracion de pagina y URL de la API.
- `frontend/presentation/`: vistas y componentes de interfaz.
- `frontend/application/`: casos de uso de la aplicacion.
- `frontend/infrastructure/`: cliente HTTP para FastAPI.

Flujo principal:

1. La vista captura entradas del usuario.
2. El caso de uso transforma la accion de UI en una operacion.
3. El cliente HTTP invoca el endpoint correspondiente.
4. La vista renderiza el resultado o un error controlado.

### Estructura de carpetas

```text
TA_ape2/
├── backend/
│   └── main.py
├── frontend/
│   ├── app.py
│   ├── config.py
│   ├── application/
│   │   ├── __init__.py
│   │   └── language_use_cases.py
│   ├── infrastructure/
│   │   ├── __init__.py
│   │   └── http_client.py
│   └── presentation/
│       ├── __init__.py
│       ├── components.py
│       └── views.py
├── .gitignore
└── README.md
```

## Endpoints del backend

- `POST /generate`
- `POST /membership`
- `POST /union`
- `POST /concatenate`
- `POST /kleene-star`
- `POST /kleene-plus`

## Ejecucion local

1. Activar entorno virtual:

```bash
source venv/bin/activate
```

2. Instalar dependencias:

```bash
pip install fastapi uvicorn streamlit requests
```

3. Levantar backend (desde `backend`):

```bash
uvicorn main:app --host 0.0.0.0 --port 8000 --reload
```

4. Levantar frontend (desde `frontend`):

```bash
streamlit run app.py
```

## Configuracion

La URL del backend en frontend puede sobrescribirse con:

```bash
export FORMAL_LANG_API_URL="http://localhost:8000"
```

Si no se define, usa `http://localhost:8000`.

## Notas tecnicas

- El manejo de errores de red esta centralizado en `ApiClient`.
- Las vistas no conocen detalles de HTTP, solo invocan casos de uso.
- Para agregar una nueva operacion se recomienda este orden:
	1. endpoint en backend,
	2. metodo en `language_use_cases.py`,
	3. vista en `presentation/views.py`,
	4. opcion en `config.py`.
