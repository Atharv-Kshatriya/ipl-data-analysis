import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt


matches_df   = pd.read_csv("matches.csv")
deliveries_df = pd.read_csv("deliveries.csv")


sns.set_theme(style="darkgrid", palette="viridis")
plt.rcParams.update({"figure.dpi": 120, "axes.titlesize": 12, "axes.titleweight": "bold"})


# FIGURE 1 — Overall IPL Analysis (2x2 grid)

fig1, axes = plt.subplots(2, 2, figsize=(14, 12))
fig1.suptitle("IPL — Overall Analysis", fontsize=16, fontweight="bold", y=1.01)

# 1. Most Successful Teams
team_wins = matches_df["winner"].value_counts().dropna()
sns.barplot(
    x=team_wins.values,
    y=team_wins.index,
    palette="autumn",
    ax=axes[0, 0]
)
axes[0, 0].set_title("Most Successful Teams in IPL")
axes[0, 0].set_xlabel("Number of Wins")
axes[0, 0].set_ylabel("Team")
for bar in axes[0, 0].patches:
    axes[0, 0].text(
        bar.get_width() + 0.3,
        bar.get_y() + bar.get_height() / 2,
        str(int(bar.get_width())),
        va="center", fontsize=9
    )

# 2. Toss Winner = Match Winner (with toss decision breakdown)
toss_match_win = matches_df[matches_df["toss_winner"] == matches_df["winner"]]
sns.countplot(
    y="winner",
    data=toss_match_win,
    order=toss_match_win["winner"].value_counts().index,
    hue="toss_decision",
    palette="viridis",
    ax=axes[0, 1]
)
axes[0, 1].set_title("Teams Winning Both Toss & Match")
axes[0, 1].set_xlabel("Count")
axes[0, 1].set_ylabel("Team")
axes[0, 1].legend(title="Toss Decision", fontsize=8)

# 3. Top 10 Batsmen by Runs
top_batsmen = (
    deliveries_df.groupby("batter")["batsman_runs"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
    .reset_index()
)
top_batsmen.columns = ["Batsman", "Runs"]
sns.barplot(
    data=top_batsmen,
    x="Batsman", y="Runs",
    palette="viridis",
    ax=axes[1, 0]
)
axes[1, 0].set_title("Top 10 Batsmen by Total Runs")
axes[1, 0].set_xlabel("Batsman")
axes[1, 0].set_ylabel("Total Runs")
axes[1, 0].tick_params(axis="x", rotation=45)
for bar in axes[1, 0].patches:
    axes[1, 0].text(
        bar.get_x() + bar.get_width() / 2,
        bar.get_height() + 20,
        str(int(bar.get_height())),
        ha="center", fontsize=8
    )

# 4. Top 10 Bowlers by Wickets
top_bowlers = (
    deliveries_df.groupby("bowler")["is_wicket"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
    .reset_index()
)
top_bowlers.columns = ["Bowler", "Wickets"]
sns.barplot(
    data=top_bowlers,
    x="Bowler", y="Wickets",
    palette="magma",
    ax=axes[1, 1]
)
axes[1, 1].set_title("Top 10 Bowlers by Wickets Taken")
axes[1, 1].set_xlabel("Bowler")
axes[1, 1].set_ylabel("Total Wickets")
axes[1, 1].tick_params(axis="x", rotation=45)
for bar in axes[1, 1].patches:
    axes[1, 1].text(
        bar.get_x() + bar.get_width() / 2,
        bar.get_height() + 0.3,
        str(int(bar.get_height())),
        ha="center", fontsize=8
    )

plt.tight_layout()
#plt.savefig("ipl_overall_analysis.png", bbox_inches="tight")
plt.show()


# FIGURE 2 — CSK vs MI Head-to-Head

teams = ["Mumbai Indians", "Chennai Super Kings"]
h2h_df = matches_df[
    matches_df["team1"].isin(teams) &
    matches_df["team2"].isin(teams)
].copy()

fig2, (ax1, ax2) = plt.subplots(1, 2, figsize=(13, 5))
fig2.suptitle("CSK vs MI — Head to Head Analysis", fontsize=15, fontweight="bold")

# 1. Win Count
win_counts = h2h_df["winner"].value_counts().reset_index()
win_counts.columns = ["Team", "Wins"]
colors = ["#004BA0", "#F5A623"]   # MI blue, CSK gold
sns.barplot(data=win_counts, x="Team", y="Wins", palette=colors, ax=ax1)
ax1.set_title("Total Wins — CSK vs MI")
ax1.set_xlabel("Team")
ax1.set_ylabel("Number of Wins")
for bar in ax1.patches:
    ax1.text(
        bar.get_x() + bar.get_width() / 2,
        bar.get_height() + 0.2,
        str(int(bar.get_height())),
        ha="center", fontsize=11, fontweight="bold"
    )

# 2. Toss + Match Win with Toss Decision
toss_win_h2h = h2h_df[h2h_df["toss_winner"] == h2h_df["winner"]]
sns.countplot(
    y="winner",
    data=h2h_df,
    order=toss_win_h2h["toss_winner"].value_counts().index,
    hue="toss_decision",
    palette="viridis",
    ax=ax2
)
ax2.set_title("Toss & Match Win — by Decision")
ax2.set_xlabel("Count")
ax2.set_ylabel("Team")
ax2.legend(title="Toss Decision", fontsize=9)

plt.tight_layout()
#plt.savefig("ipl_csk_vs_mi.png", bbox_inches="tight")
plt.show()

#print("Analysis complete. Charts saved as PNG files.")