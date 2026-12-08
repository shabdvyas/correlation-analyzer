# Correlation Analyzer

![Python](https://img.shields.io/badge/Python-3.8%2B-blue) ![License](https://img.shields.io/badge/License-MIT-green) ![CLI](https://img.shields.io/badge/Type-CLI-orange)

A command-line tool that measures how strongly two datasets move together, using Pearson correlation and covariance.

## Features

- Pearson correlation coefficient (r) from -1 to +1
- Covariance between the two datasets
- Plain-English strength label (very strong, strong, moderate, weak, none)
- Input validation for mismatched or constant lists
- Built-in demo when run with no arguments

## How to Run

```bash
python3 correlation_analyzer.py 1,2,3,4,5 2,4,5,4,5
python3 correlation_analyzer.py
```

## Example Output

```
Correlation Analyzer - demo
========================================
X: [1, 2, 3, 4, 5, 6, 7, 8]
Y: [2, 4, 5, 4, 5, 7, 8, 9]
Pearson r : 0.9512 (very strong, positive)
Covariance: 4.4375
```

## Author

**Shabd Vyas**
