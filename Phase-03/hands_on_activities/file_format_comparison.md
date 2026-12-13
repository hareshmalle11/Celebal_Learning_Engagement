# Weather CSV and Parquet Comparison

This activity converts hourly weather data from the Phase 2 REST API exercise
to Parquet, then compares file size and Pandas full-file read time.

## Results

| Measure | CSV | Parquet |
|---|---:|---:|
| Rows | 24 | 24 |
| File size | 1,195 bytes | 5,299 bytes |
| Median full-file read time | 1.009 ms | 2.031 ms |

For this 24-row snapshot, Parquet was **343.4% larger** than CSV and took about
**101.3% longer** to read in this run.

## Insights

- The small weather dataset is a poor fit for Parquet when comparing complete
  files: Parquet metadata and encoding add overhead, making it larger and slower
  to read here.
- CSV is compact and fast for this small dataset, while remaining easy to
  inspect and exchange.
- Parquet's columnar storage and compression are more useful for larger
  analytical datasets, particularly when queries read only selected columns.
- The weather API can return different forecasts over time, and timings vary
  by machine and cache state. Treat these numbers as a measurement of this
  particular CSV snapshot, not as a general performance guarantee.

## How to reproduce

Run `python Phase-03/hands_on_activities/compare_file_formats.py` from the
repository root. The script reads
`Phase-02/hands_on_activities/rest_api/weather.csv`, writes
`Phase-03/hands_on_activities/weather.parquet`, verifies that the data matches,
and reports the current file sizes and median read times. Each timing is the
median of 30 reads after three warm-up reads.
