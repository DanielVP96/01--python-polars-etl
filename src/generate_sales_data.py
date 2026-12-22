import os
import random
from pathlib import Path
from dotenv import load_dotenv
import polars as pl

def generate_dataset(n_rows: int = 1_000_000) -> Path:
    load_dotenv()
    raw_dir = Path(os.getenv("DATA_RAW_DIR","data/raw"))
    raw_dir.mkdir(parents=True, exist_ok=True)
    output_path = raw_dir / "ventas_raw.csv"

    random.seed(42)
    regions = ["LATAM", "NA", "EMEA", "APAC"]
    categories = ["Cloud", "Analytics", "Security", "Storage", "Support"]
    statuses = ["COMPLETED", "COMPLETED", "COMPLETED", "PENDING", "CANCELLED"]
    channels = ["WEB", "PARTNER", "DIRECT"]

    df = pl.DataFrame(
        {
            "order_id": range(1, n_rows + 1),
            "customer_id": [random.randint(1000, 99999) for _ in range(n_rows)],
            "region": [random.choice(regions) for _ in range(n_rows)],
            "category": [random.choice(categories) for _ in range(n_rows)],
            "status": [random.choice(statuses) for _ in range(n_rows)],
            "channel": [random.choice(channels) for _ in range(n_rows)],
            "quantity": [random.randint(1, 20) for _ in range(n_rows)],
            "unit_price": [round(random.uniform(15.0, 450.0), 2) for _ in range(n_rows)],
            "discount_pct": [random.choice([0.0, 0.05, 0.10, 0.15]) for _ in range(n_rows)],
            "order_date": [f"2025-{random.randint(1,12):02d}-{random.randint(1,28):02d}" for _ in range(n_rows)],
            "currency": ["USD"] * n_rows,
            "notes": ["standard_order_metadata_payload_for_io_simulation"] * n_rows,
        }
    )

    df.write_csv(output_path)
    size_mb = output_path.stat().st_size / (1024 *1024)
    print(f"[OK] Generado {output_path} | Filas: {n_rows:,} | Tamaño: {size_mb:.2f} MB")
    return output_path

if __name__ == "__main__":
    generate_dataset()