# CSV and Parquet Comparison

This activity converts the REST API posts CSV to Parquet, then compares file
size and the time Pandas takes to read each complete file.

## Results

| Measure | CSV | Parquet |
|---|---:|---:|
| Rows | 100 | 100 |
| File size | 21,040 bytes | 14,283 bytes |
| Median full-file read time | 1.246 ms | 1.503 ms |

Parquet was **32.1% smaller** for this dataset. Its full-file read was about
**20.6% slower** in this run.

## Insights

- Parquet reduced storage space because it stores typed column data in a
  compressed binary format.
- CSV was faster to read here. This is a very small dataset, so the fixed cost
  of opening and decoding Parquet can outweigh its storage and scanning benefits.
- These timings are local measurements, not a general guarantee. Results can
  vary with the machine, storage, cache state, data size, and columns queried.
- Parquet is usually a better fit for larger analytical datasets, especially
  when a query reads only a few columns. CSV remains convenient for simple
  exchange and manual inspection.

## How to reproduce

Run `python Phase-03/hands_on_activities/compare_file_formats.py` from the
repository root. The script reads the source CSV in
`Phase-02/hands_on_activities/rest_api/posts.csv`, writes
`Phase-03/hands_on_activities/posts.parquet`, verifies that the data matches,
and reports the current file sizes and median read times. Each timing is the
median of 30 reads after three warm-up reads.
