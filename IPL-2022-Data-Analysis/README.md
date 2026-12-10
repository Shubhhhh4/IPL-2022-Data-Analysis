# IPL 2022 Data Analysis

A Python exploratory data analysis project based on the supplied IPL 2022 match-level dataset.

## Project overview
This project explores match outcomes, team wins, toss decisions, chasing vs. defending, player-of-the-match awards, leading match scorers, bowling mentions, and venue scoring patterns.

## Tech stack
- Python 3.9+
- Pandas
- Matplotlib
- Jupyter Notebook

## Repository structure
```text
IPL-2022-Data-Analysis/
├── data/
│   └── ipl_2022_matches.csv
├── results/
│   ├── summary.md
│   ├── team_wins.csv
│   ├── toss_decisions.csv
│   ├── chasing_vs_defending.csv
│   └── average_scores_by_venue.csv
├── visualizations/
│   └── *.png
├── IPL_2022_Analysis.ipynb
├── ipl_analysis.py
├── requirements.txt
└── .gitignore
```

## Setup and run
```bash
git clone https://github.com/YOUR-USERNAME/IPL-2022-Data-Analysis.git
cd IPL-2022-Data-Analysis
python -m venv .venv
# Windows:
.venv\Scripts\activate
# macOS/Linux:
source .venv/bin/activate
pip install -r requirements.txt
python ipl_analysis.py
```

To explore interactively:
```bash
jupyter notebook IPL_2022_Analysis.ipynb
```

## Key results
See [`results/summary.md`](results/summary.md) for metrics calculated from the included CSV. Charts are saved under [`visualizations/`](visualizations/).

## Dataset
The included CSV was supplied with the original project. It contains 74 match records and 20 columns. The original project report cites ESPN's database as the dataset reference. Please retain appropriate attribution if redistributing the data.

## Notes
- All paths are relative to the repository, so the project is portable across computers.
- The original notebooks contained machine-specific Windows/Kaggle file paths. This repository version replaces them with portable relative paths.
- Team labels and spellings are retained as found in the source CSV.
