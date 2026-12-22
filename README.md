    ### Día 1 — Inicio de proyecto
    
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

  ## Benchmarks y Observaciones Técnicas

    ### Día 2 — Polars Eager vs. Lazy API (CSV, 1,000,000 filas / ~112 MB)

    | Modo de Ejecución | Tiempo Medido | Speedup | Plan de Ejecución |
    | :--- | :---: | :---: | :--- |
    | Eager (`pl.read_csv`) | `0.108s` | `1.00x` | Carga las 12 columnas completas en RAM antes de filtrar |
    | Lazy (`pl.scan_csv` + `.collect()`) | `0.131s` | `0.83x` | Aplica *Projection Pushdown* y *Predicate
    Pushdown* en lectura |

    **Conclusión de ingeniería:**
    - Con 1M de filas (~112 MB) en formato **CSV**, `Lazy` no supera en tiempo a `Eager` porque el archivo cabe
    holgadamente en RAM/caché del SO, el lector CSV debe escanear las líneas de texto en ambos casos y el
    *Query Optimizer* añade ~23 ms de costo fijo de planificación.
    - Aun así, se mantiene el patrón **Lazy** como estándar del pipeline porque reduce el pico de memoria (al
    descartar columnas no usadas como `notes` desde la lectura) y escala a datasets multi-GB o en formato
    columnar **Parquet** (evaluado en el Día 4), donde el *pushdown* sí evita leer bytes del disco.
