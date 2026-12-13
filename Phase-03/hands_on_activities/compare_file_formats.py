from pathlib import Path
from statistics import median
from time import perf_counter

import pandas as pd


ACTIVITY_DIR = Path(__file__).resolve().parent
PROJECT_ROOT = ACTIVITY_DIR.parents[1]
CSV_FILE = (
    PROJECT_ROOT
    / "Phase-02"
    / "hands_on_activities"
    / "rest_api"
    / "weather.csv"
)
PARQUET_FILE = ACTIVITY_DIR / "weather.parquet"
REPEATS = 30


def median_read_time(read_function, file_path):
    # Warm up the reader, then time several reads and use the median.
    for _ in range(3):
        read_function(file_path)

    read_times = []
    for _ in range(REPEATS):
        start_time = perf_counter()
        read_function(file_path)
        read_times.append(perf_counter() - start_time)

    return median(read_times)


def main():
    # Load the source CSV and save the same data in compressed Parquet format.
    csv_data = pd.read_csv(CSV_FILE)
    csv_data.to_parquet(PARQUET_FILE, index=False, compression="snappy")

    # Confirm that converting formats did not change the table's data.
    parquet_data = pd.read_parquet(PARQUET_FILE)
    pd.testing.assert_frame_equal(csv_data, parquet_data)

    # Compare full-file reads using the same Pandas DataFrame readers.
    csv_read_time = median_read_time(pd.read_csv, CSV_FILE)
    parquet_read_time = median_read_time(pd.read_parquet, PARQUET_FILE)

    csv_size = CSV_FILE.stat().st_size
    parquet_size = PARQUET_FILE.stat().st_size
    size_difference = abs(parquet_size - csv_size) / csv_size * 100

    print(f"Rows: {len(csv_data)}")
    print(f"CSV size: {csv_size:,} bytes")
    print(f"Parquet size: {parquet_size:,} bytes")
    if parquet_size <= csv_size:
        print(f"Parquet size reduction: {size_difference:.1f}%")
    else:
        print(f"Parquet size increase: {size_difference:.1f}%")
    print(f"CSV median read time: {csv_read_time * 1000:.3f} ms")
    print(f"Parquet median read time: {parquet_read_time * 1000:.3f} ms")
    print(f"Parquet file: {PARQUET_FILE}")


if __name__ == "__main__":
    main()
