# Unique Integers – Programming Assignment 1

## Project Description

This project implements a memory-efficient algorithm that reads integers from input files, validates the data, removes duplicates, and generates sorted output files.

## Algorithm

The implementation uses a bitset to track unique integers within the range of -1023 to 1023. It avoids built-in lists, sets, arrays, and sorting functions.

## Features

- Supports positive and negative integers.
- Skips empty lines and invalid inputs.
- Removes duplicate integers.
- Generates results in increasing order.
- Measures execution time in milliseconds.
- Measures peak Python memory allocations in bytes.
- Processes multiple input files automatically.

## Project Structure

- `code/src/UniqueInt.py` – Python implementation.
- `sample_inputs/` – Provided input files.
- `sample_results/` – Generated output files.
- `results_for_sample_inputs/` – Provided expected results.

## How to Run

From the `hw01` directory, execute:

```bash
python3 code/src/UniqueInt.py
```

## Performance Measurement

Runtime is measured using `time.perf_counter()`, while peak Python memory allocations are measured using `tracemalloc`.

## Author

Chioma Mmadu Peace

Software Engineering – Enterprise Web Development
