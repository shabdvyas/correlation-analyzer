#!/usr/bin/env python3
"""Correlation Analyzer - Pearson correlation and covariance between two datasets.
Usage: python3 correlation_analyzer.py 1,2,3,4,5 2,4,5,4,5
       python3 correlation_analyzer.py        (runs a built-in demo)
"""
import math
import sys


def parse_list(text):
    return [float(v) for v in text.split(",")]


def pearson(x, y):
    if len(x) != len(y) or len(x) < 2:
        raise ValueError("Both lists need the same length (at least 2).")
    n = len(x)
    mean_x = sum(x) / n
    mean_y = sum(y) / n
    cov = sum((a - mean_x) * (b - mean_y) for a, b in zip(x, y)) / n
    var_x = sum((a - mean_x) ** 2 for a in x) / n
    var_y = sum((b - mean_y) ** 2 for b in y) / n
    if var_x == 0 or var_y == 0:
        raise ValueError("Correlation is undefined when a list has zero variance.")
    return cov / math.sqrt(var_x * var_y), cov


def strength(r):
    a = abs(r)
    if a >= 0.9:
        return "very strong"
    if a >= 0.7:
        return "strong"
    if a >= 0.4:
        return "moderate"
    if a >= 0.2:
        return "weak"
    return "very weak / none"


def main():
    if len(sys.argv) < 3:
        print("Correlation Analyzer - demo")
        print("=" * 40)
        x = [1, 2, 3, 4, 5, 6, 7, 8]
        y = [2, 4, 5, 4, 5, 7, 8, 9]
        r, cov = pearson(x, y)
        print(f"X: {x}")
        print(f"Y: {y}")
        print(f"Pearson r : {r:.4f} ({strength(r)}, {'positive' if r > 0 else 'negative'})")
        print(f"Covariance: {cov:.4f}")
        return
    x = parse_list(sys.argv[1])
    y = parse_list(sys.argv[2])
    r, cov = pearson(x, y)
    print("Correlation Analyzer")
    print("=" * 40)
    print(f"X: {x}")
    print(f"Y: {y}")
    print(f"Pearson r : {r:.4f}")
    print(f"Strength   : {strength(r)} {'positive' if r > 0 else 'negative' if r < 0 else ''} correlation")
    print(f"Covariance : {cov:.4f}")


if __name__ == "__main__":
    main()
