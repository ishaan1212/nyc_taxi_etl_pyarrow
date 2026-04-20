from pathlib import Path
import yaml
import pyarrow.parquet as pq


def load_config(config_path: str = "config/config.yaml") -> dict:
    with open(config_path, "r", encoding="utf-8") as file:
        return yaml.safe_load(file)


def get_raw_files(raw_dir: str, taxi_type: str, year: int, months: list[str]) -> list[Path]:
    files = []
    for month in months:
        file_path = Path(raw_dir) / f"{taxi_type}_tripdata_{year}-{month}.parquet"
        if file_path.exists():
            files.append(file_path)
        else:
            print(f"[WARNING] Missing file: {file_path}")
    return files


def inspect_with_parquet_file(file_path: Path, sample_columns: list[str]) -> None:
    parquet_file = pq.ParquetFile(file_path)

    print("\n" + "=" * 100)
    print(f"INSPECTING WITH ParquetFile(): {file_path.name}")
    print("=" * 100)

    print("\nSchema:")
    print(parquet_file.schema)

    print(f"\nNumber of row groups: {parquet_file.num_row_groups}")

    arrow_table = parquet_file.read(columns=sample_columns)

    print(f"\nArrow table rows: {arrow_table.num_rows}")
    print(f"Arrow table columns: {arrow_table.num_columns}")

    print("\nColumn names:")
    print(arrow_table.column_names)

    print("\nFirst 5 rows as pandas:")
    print(arrow_table.slice(0, 5).to_pandas())


def inspect_with_read_table(file_path: Path, sample_columns: list[str]) -> None:
    print("\n" + "=" * 100)
    print(f"INSPECTING WITH read_table(): {file_path.name}")
    print("=" * 100)

    arrow_table = pq.read_table(file_path, columns=sample_columns)

    print(f"\nArrow table rows: {arrow_table.num_rows}")
    print(f"Arrow table columns: {arrow_table.num_columns}")

    print("\nSchema:")
    print(arrow_table.schema)

    print("\nColumn names:")
    print(arrow_table.column_names)

    print("\nFirst 5 rows as pandas:")
    print(arrow_table.slice(0, 5).to_pandas())


def main() -> None:
    config = load_config()

    raw_dir = config["paths"]["raw_data"]
    taxi_type = config["dataset"]["taxi_type"]
    year = config["dataset"]["year"]
    months = config["dataset"]["months"]
    sample_columns = config["columns"]["sample_columns"]

    parquet_files = get_raw_files(raw_dir, taxi_type, year, months)

    if not parquet_files:
        print("[ERROR] No parquet files found.")
        return

    for file_path in parquet_files:
        inspect_with_parquet_file(file_path, sample_columns)
        inspect_with_read_table(file_path, sample_columns)


if __name__ == "__main__":
    main()