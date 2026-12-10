"""IPL 2022 match analysis using Pandas and Matplotlib."""
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parent
DATA_PATH = ROOT / "data" / "ipl_2022_matches.csv"
OUTPUT_DIR = ROOT / "visualizations"
RESULTS_DIR = ROOT / "results"

def load_data(path=DATA_PATH):
    df = pd.read_csv(path)
    required = ["match_winner", "won_by", "toss_decision", "venue",
                "player_of_the_match", "top_scorer", "highscore"]
    missing = [col for col in required if col not in df.columns]
    if missing:
        raise ValueError(f"Dataset is missing required columns: {missing}")
    return df

def save_bar(series, title, xlabel, filename, color="#4263eb", top=None):
    values = series.value_counts().head(top) if top else series.value_counts()
    fig, ax = plt.subplots(figsize=(11, 6))
    values.sort_values().plot(kind="barh", ax=ax, color=color)
    ax.set_title(title, fontsize=15, weight="bold")
    ax.set_xlabel(xlabel)
    ax.set_ylabel("")
    ax.grid(axis="x", alpha=.25)
    fig.tight_layout()
    fig.savefig(OUTPUT_DIR / filename, dpi=160)
    plt.close(fig)

def run_analysis():
    OUTPUT_DIR.mkdir(exist_ok=True)
    RESULTS_DIR.mkdir(exist_ok=True)
    df = load_data()
    df["won_by_category"] = df["won_by"].map({"Wickets": "Chasing", "Runs": "Defending"}).fillna("Other")

    # Charts
    save_bar(df["match_winner"], "IPL 2022 Matches Won by Team", "Matches won", "matches_won_by_team.png")
    save_bar(df["player_of_the_match"], "Player of the Match Awards", "Awards", "player_of_match_awards.png", top=15)
    save_bar(df["top_scorer"], "Top Run Scorers (match top scorer)", "Appearances as top scorer", "top_scorers.png", top=15)
    save_bar(df["best_bowling"], "Best Bowling Mentions", "Appearances", "best_bowling_mentions.png", top=15)
    save_bar(df["venue"], "Matches by Venue", "Matches", "matches_by_venue.png", top=15)

    # Chase vs defend and toss decision
    for column, title, filename in [
        ("won_by_category", "Wins by Chasing vs Defending", "chasing_vs_defending.png"),
        ("toss_decision", "Toss Decisions", "toss_decisions.png"),
        ("stage", "Matches by Tournament Stage", "matches_by_stage.png")
    ]:
        counts = df[column].value_counts()
        fig, ax = plt.subplots(figsize=(7, 6))
        ax.pie(counts.values, labels=counts.index, autopct="%1.1f%%", startangle=90)
        ax.set_title(title, weight="bold")
        fig.tight_layout()
        fig.savefig(OUTPUT_DIR / filename, dpi=160)
        plt.close(fig)

    # Venue-level innings scoring
    venue_scores = df.groupby("venue")[["first_ings_score", "second_ings_score"]].mean().sort_values("first_ings_score")
    fig, ax = plt.subplots(figsize=(12, 7))
    venue_scores.plot(kind="bar", ax=ax)
    ax.set_title("Average Innings Scores by Venue", weight="bold")
    ax.set_ylabel("Average runs")
    ax.set_xlabel("")
    ax.tick_params(axis="x", rotation=55)
    ax.grid(axis="y", alpha=.25)
    fig.tight_layout()
    fig.savefig(OUTPUT_DIR / "average_innings_scores_by_venue.png", dpi=160)
    plt.close(fig)

    # Summary metrics and tables
    team_wins = df["match_winner"].value_counts().rename_axis("team").reset_index(name="wins")
    team_wins.to_csv(RESULTS_DIR / "team_wins.csv", index=False)
    toss_counts = df["toss_decision"].value_counts().rename_axis("toss_decision").reset_index(name="matches")
    toss_counts.to_csv(RESULTS_DIR / "toss_decisions.csv", index=False)
    chase_defend = df["won_by_category"].value_counts().rename_axis("result_type").reset_index(name="matches")
    chase_defend.to_csv(RESULTS_DIR / "chasing_vs_defending.csv", index=False)
    venue_scores.to_csv(RESULTS_DIR / "average_scores_by_venue.csv")

    top_team, top_wins = team_wins.iloc[0]["team"], int(team_wins.iloc[0]["wins"])
    top_player = df["player_of_the_match"].value_counts().index[0]
    top_player_awards = int(df["player_of_the_match"].value_counts().iloc[0])
    top_scorer = df.groupby("top_scorer")["highscore"].max().sort_values(ascending=False).index[0]
    top_score = int(df.groupby("top_scorer")["highscore"].max().max())
    chase = int((df["won_by_category"] == "Chasing").sum())
    defend = int((df["won_by_category"] == "Defending").sum())
    toss_field = int((df["toss_decision"] == "Field").sum())
    toss_bat = int((df["toss_decision"] == "Bat").sum())

    summary = f"""# IPL 2022 Analysis — Results

- Matches in dataset: **{len(df)}**
- Teams represented as match winners: **{df['match_winner'].nunique()}**
- Most match wins: **{top_team} ({top_wins})**
- Most Player of the Match awards: **{top_player} ({top_player_awards})**
- Highest individual match score recorded in `highscore`: **{top_score} by {top_scorer}**
- Wins by chasing (won by wickets): **{chase}**
- Wins by defending (won by runs): **{defend}**
- Toss decisions to field: **{toss_field}**
- Toss decisions to bat: **{toss_bat}**

## Notes
These results are calculated directly from the included CSV file. The dataset contains one row per match and 74 rows in total. Counts may differ from the original project PDF's sample chart because that document reports a smaller subset for some of its examples. Team spellings and labels are preserved as supplied in the dataset.
"""
    (RESULTS_DIR / "summary.md").write_text(summary, encoding="utf-8")
    print(summary)
    print(f"Created {len(list(OUTPUT_DIR.glob('*.png')))} charts in {OUTPUT_DIR}")
    return df

if __name__ == "__main__":
    run_analysis()
