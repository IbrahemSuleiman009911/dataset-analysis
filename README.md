# Video Game Sales Analysis

## Dataset:
Video Game Sales by GregorySmith (Kaggle): https://www.kaggle.com/datasets/gregorut/videogamesales
File: data/vgsales.csv (16,598 rows, 11 columns)

## How to run:
1. Install the libraries: pip install pandas numpy
2. Run the script: python analysis.py

## Findings:
After dropping 271 rows with a missing year, 16,327 games remain. Sales are very uneven: the average game sold 0.54 million copies, but the standard deviation is 1.57 million and the top game, Wii Sports, sold 82.74 million. Only 2,032 games, about 12%, sold over 1 million copies. Action has the most games (3,253), and Adventure has the lowest average sales at 0.18 million.

Limitation: the 271 games with a missing year were dropped, so they are not part of the analysis.