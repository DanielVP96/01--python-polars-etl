import os
import time
from pathlib import Path

import polars as pl
from dotenv import load_dotenv


def run_eager(csv_path: Path) -> tuple[pl.DataFrame, float]:
    t0 = time.perf_counter()
    # Lee las 12 columnas y 1M de filas completas a RAM antes de filtrar
    df = pl.read_csv(csv_path)
    result = (
        df.filter((pl.col("region") == "LATAM") & (pl.col("status") == "COMPLETED"))
        .select(["category", "quantity", "unit_price", "discount_pct"])
        .with_columns(
            (
                pl.col("quantity")
                * pl.col("unit_price")
                * (1 - pl.col("discount_pct"))
            ).alias("net_revenue")
        )
        .group_by("category")
        .agg(
            pl.col("net_revenue").sum().round(2).alias("total_revenue"),
            pl.len().alias("completed_orders"),
        )
        .sort("total_revenue", descending=True)
    )
    elapsed = time.perf_counter() - t0
    return result, elapsed


def build_lazy_query(csv_path: Path) -> pl.LazyFrame:
    # scan_csv NO carga datos a RAM; solo registra el origen en el grafo lógico
    return (
        pl.scan_csv(csv_path)
        .filter((pl.col("region") == "LATAM") & (pl.col("status") == "COMPLETED"))
        .select(["category", "quantity", "unit_price", "discount_pct"])
        .with_columns(
            (
                pl.col("quantity")
                * pl.col("unit_price")
                * (1 - pl.col("discount_pct"))
            ).alias("net_revenue")
        )
        .group_by("category")
        .agg(
            pl.col("net_revenue").sum().round(2).alias("total_revenue"),
            pl.len().alias("completed_orders"),
        )
        .sort("total_revenue", descending=True)
    )


def main() -> None:
    load_dotenv()
    csv_path = Path(os.getenv("DATA_RAW_DIR", "data/raw")) / "ventas_raw.csv"

    lazy_query = build_lazy_query(csv_path)

    print("=== 1. PLAN SIN OPTIMIZAR (NAIVE PLAN) ===")
    print(lazy_query.explain(optimized=False))

    print("=== 2. PLAN OPTIMIZADO (QUERY OPTIMIZER) ===")
    print(lazy_query.explain(optimized=True))

    # Benchmark Lazy
    t0 = time.perf_counter()
    lazy_result = lazy_query.collect()
    lazy_time = time.perf_counter() - t0

    # Benchmark Eager
    eager_result, eager_time = run_eager(csv_path)

    # Verificación estricta de equivalencia de resultados
    assert lazy_result.equals(eager_result), "Los resultados Eager y Lazy difieren"

    print("=== 3. RESULTADO AGREGADO (LATAM · COMPLETED) ===")
    print(lazy_result)
    print(
        f"\n[BENCHMARK] Eager: {eager_time:.3f}s | Lazy: {lazy_time:.3f}s | Speedup: {eager_time / lazy_time:.2f}x"
    )


if __name__ == "__main__":
    main()
