\## Step 2: Paste the Portfolio Template



Copy the markdown block below and paste it directly into your open Notepad window. This structural framework outlines the pipeline's technical stack and macroeconomic insights for reviewers:



```markdown

\# CompoundPulse: Fixed-Income Real Return Pipeline



A programmatic data pipeline designed to quantify the destructive impact of inflation on retail fixed-income assets. The system automates data ingestion, processes net real yields, and generates publication-grade visualizations tracking the purchasing power gap from 2021 through 2026.



\## 📊 Core Insight

The pipeline exposes the \*\*"Fixed-Income Illusion."\*\* While nominal yields appear stable, macroeconomic shifts can severely degrade wealth. In late 2022, net real returns bottomed out at approximately \*\*-5.5%\*\*, demonstrating significant purchasing power destruction for low-yield asset holders during high-inflation regimes.



\## 🛠️ Technical Architecture \& Stack

\* \*\*Language:\*\* Python 3.x

\* \*\*Data Ingestion:\*\* Automated handling of macroeconomic datasets (FRED consumer price index and treasury yields)

\* \*\*Data Processing \& Transformation:\*\* `pandas` and `numpy` for data alignment, inflation adjustments, and net real return calculations

\* \*\*Data Visualization:\*\* `matplotlib` for generating granular trend analyses (`purchasing\_power\_gap.png`)



\## 🗂️ Repository Structure

\* `real\_returns.py` - Core execution script containing data extraction, cleaning, and computation logic.

\* `purchasing\_power\_gap.png` - Visual output demonstrating the real return vs. inflation baseline.

\* `consumer price index.csv` / `U.S Treasury Securities.csv` - Underlying data streams.

\* `.gitignore` - Prevents version control tracking of redundant system caches and draft spreadsheets.



\## 🚀 How to Run

1\. Clone the repository:

```bash

&#x20;  git clone \[https://github.com/henrysserwadda134/compound-pulse.git](https://github.com/henrysserwadda134/compound-pulse.git)

