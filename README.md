# 🏏 IPL Data Analysis

A comprehensive exploratory data analysis (EDA) project on the Indian Premier League (IPL) using Python. This project uncovers performance trends, player statistics, and match insights from real IPL match and delivery data.

---

## 📊 Project Overview

This project analyzes two IPL datasets — match-level and ball-by-ball delivery data — to extract meaningful insights about teams, players, and match outcomes.

---

## 🔍 Analyses Performed

### Overall IPL Insights
- **Most Successful Teams** — ranked by total wins across all IPL seasons
- **Top 10 Batsmen** — players with the highest total runs scored
- **Top 10 Bowlers** — players with the most wickets taken
- **Toss vs Match Winning Trend** — how toss decisions (bat/field) influence match results across all teams

### CSK vs MI — Head to Head Analysis
- **Win count comparison** between Chennai Super Kings and Mumbai Indians
- **Toss and match winning correlation** — which team benefits more from winning the toss

---

## 🛠️ Tools & Libraries

| Library | Purpose |
|---------|---------|
| `pandas` | Data loading and manipulation |
| `numpy` | Numerical operations |
| `matplotlib` | Chart plotting and layout |
| `seaborn` | Statistical visualizations |
| `scipy` | Scientific computing support |

---

## 📁 Project Structure

```
ipl-data-analysis/
├── ipl_analysis.py       ← main analysis script
├── matches.csv           ← match-level IPL dataset
├── deliveries.csv        ← ball-by-ball IPL dataset
└── README.md
```

---

## 📂 Dataset

- **matches.csv** — match details including teams, venue, toss, winner, player of match
- **deliveries.csv** — ball-by-ball data including runs, wickets, batsman, bowler

> Dataset sourced from [Kaggle — IPL Complete Dataset](https://www.kaggle.com/datasets/patrickb1912/ipl-complete-dataset-20082020)

---

## ▶️ How to Run

```bash
# 1. Clone the repository
git clone https://github.com/yourusername/ipl-data-analysis.git
cd ipl-data-analysis

# 2. Install dependencies
pip install pandas numpy matplotlib seaborn scipy

# 3. Run the analysis
python ipl_analysis.py
```

---

## 📈 Key Findings

- **Mumbai Indians** have the most wins in IPL history
- Winning the toss and choosing to **field first** has a higher win correlation
- **Virat Kohli** leads in total runs scored across all seasons
- **Lasith Malinga** is among the top wicket takers in IPL history

---

## 🚀 Future Scope

- [1] Add ML model to predict match winner
- [2] Score prediction using regression
- [3] Season-wise trend analysis
- [4] Interactive dashboard using Plotly or Streamlit

---

## 👨‍💻 Author

**Atharv Kshatriya**  
ECE student , Indian Institute Of Information Technology, Nagpur