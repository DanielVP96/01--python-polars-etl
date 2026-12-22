import os
from pathlib import Path
from dotenv import load_dotenv
import polars as pl

def main() -> None:

	# Carga variables desde .env sin sobrescribir variables ya definidas en el SO
	load_dotenv(override=False)
	app_env = os.getenv("APP_ENV", "undefined")
	raw_dir = Path(os.getenv("DATA_RAW_DIR", "data/raw"))
	processed_dir = Path(os.getenv("DATA_PROCESSED_DIR", "data/processed"))
	print(f"[OK] Entorno activo : {app_env}")
	print(f"[OK] Versión Polars : {pl.__version__}")
	print(f"[OK] Ruta raw : {raw_dir.resolve()} (existe={raw_dir.exists()})")
	print(f"[OK] Ruta processed : {processed_dir.resolve()} (existe={processed_dir.exists()})")


if __name__ == "__main__":
	main()
