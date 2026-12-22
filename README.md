    Pipeline ETL local construido en Python moderno con Polars (Lazy API) y salida en formato columnar
    Parquet, siguiendo buenas prácticas de ingeniería de datos: entornos aislados, manejo seguro de
    variables de entorno y código modular.

    ## Estructura del proyecto

    01-python-polars-etl/
    ├── data/
    │   ├── raw/            # Datos crudos de entrada (ignorados en Git)
    │   └── processed/      # Salidas transformadas en Parquet (ignoradas en Git)
    ├── src/
    │   └── check_env.py    # Script de verificación de entorno y Polars
    ├── .env.example        # Plantilla de variables de entorno (sin secretos)
    ├── .gitignore
    ├── requirements.txt
    └── README.md

  Requisitos previos
  • Python 3.10+
  • Git

  Configuración rápida del entorno

  1. Clonar el repositorio:
    git clone git@github.com:DanielVP96/01-python-polars-etl.git
    cd 01-python-polars-etl

  2. Crear y activar el entorno virtual:
      • Git Bash / Linux / macOS:
        python -m venv .venv
        source .venv/Scripts/activate   # En Linux/macOS: source .venv/bin/activate

      • Windows PowerShell:
        python -m venv .venv
        .\.venv\Scripts\Activate.ps1

  3. Instalar dependencias:
    pip install -r requirements.txt

  4. Configurar variables de entorno locales:
    cp .env.example .env


  Verificación del entorno

    python src/check_env.py

  Salida esperada: versión activa de Polars y confirmación de que existen data/raw y data/processed.
