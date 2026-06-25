# CompoundPulse: Fixed-Income Real Return Pipeline

A programmatic data pipeline designed to quantify the destructive impact of inflation on retail fixed-income assets. The system automates data ingestion, processes net real yields, and generates publication-grade visualizations tracking the purchasing power gap from 2021 through 2026.

## Core Insight
The pipeline exposes the "Fixed-Income Illusion." While nominal yields appear stable, macroeconomic shifts can severely degrade wealth. In late 2022, net real returns bottomed out at approximately -5.5%, demonstrating significant purchasing power destruction for low-yield asset holders during high-inflation regimes.

## Technical Architecture and Stack
- Language: Python 3.x
- Data Ingestion: Automated handling of macroeconomic datasets (FRED consumer price index and treasury yields)
- Data Processing and Transformation: pandas and numpy for data alignment, inflation adjustments, and net real return calculations
- Data Visualization: matplotlib for generating granular trend analyses (purchasing_power_gap.png)

## Repository Structure
- real_returns.py - Core execution script containing data extraction, cleaning, and computation logic.
- purchasing_power_gap.png - Visual output demonstrating the real return vs. inflation baseline.
- consumer price index.csv / U.S Treasury Securities.csv - Underlying data streams.
- .gitignore - Prevents version control tracking of redundant system caches and draft spreadsheets.

## How to Run
1. Clone the repository:
   git clone https://github.com/henrysserwadda134/compound-pulse.git

2. Install dependencies:
   pip install pandas matplotlib

3. Execute the pipeline:
   python real_returns.py
