# imaging-data-toolkit

A lightweight Python toolkit for preprocessing, aggregating, and visualizing time-series *in vivo* bioluminescence imaging (BLI) data.

## Overview

The toolkit consists of two core modules that form an end-to-end data pipeline:
1. **`ImagingDataProcessor`**: Cleans raw CSV exports, organizes measurements across experimental groups and timepoints, applies logarithmic transformations, and computes summary statistics (mean, standard deviation, and standard error of the mean).
2. **`ImagingDataPlotter`**: Generates publication-ready time-course plots (linear and log-transformed) with error bars and custom styling from the processed outputs.

---

## Requirements

* Python 3.8+
* `pandas`
* `numpy`
* `matplotlib`

Install dependencies via `pip`:
```bash
pip install pandas numpy matplotlib
```

## Project Structure
```text
imaging-data-toolkit/
├── ImagingDataProcessor.py        # Core processing module
├── ImagingDataPlotter.py          # Core plotting module
├── examples/                      # Examples of both modules with simulated data
│   ├── data_simulator.ipynb
│   ├── data_process_example.ipynb
│   └── plot_example.ipynb
├── data/
│   ├── simulated_data.csv
│   └── processed_data.csv
├── results/
│   ├── Average_curve.png
│   └── Individual_curves.png
├── LICENSE
└── README.md
```

## Author
Chao Gao, PhD (in chemistry)
[![GitHub](https://img.shields.io/badge/GitHub-@chaog5-blue?style=flat&logo=github)](https://github.com/chaog5)
