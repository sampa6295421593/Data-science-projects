# 1. Top 10 batsmen by total runs
import pandas as pd
bat = pd.read_csv("Batting.csv")
top10 = bat.groupby("Player")["R"].sum().sort_values(ascending=False).head(10)
print(top10)

# 2. Top 10 strike rates — minimum 50 balls
p = bat.groupby("Player").agg(R=("R","sum"), B=("B","sum"))
p["SR"] = 100 * p["R"] / p["B"]
print(p[p["B"] >= 50].sort_values("SR", ascending=False).head(10))

# 3. Most fours and sixes
print("Most 4s:")
print(bat.groupby("Player")["4s"].sum().sort_values(ascending=False).head(1))
print("Most 6s:")
print(bat.groupby("Player")["6s"].sum().sort_values(ascending=False).head(1))

# 4. Team with the most wins
matches = bat[["Date","Team","Vs","Win"]].drop_duplicates()
print(matches[matches["Win"] == 1]
      .groupby("Team").size()
      .sort_values(ascending=False).head(10))

# 5. Highest run scorer in every match
cols = ["Date","Team","Vs"]
idx = bat.groupby(cols)["R"].idxmax()
result = bat.loc[idx, cols + ["Player","R"]]
print(result)

# 6. Chasing vs batting first
m = bat.groupby(["Date","Team","Vs"]).agg(
    Runs=("R","sum"),
    Chase=("Chase","first"),
    Win=("Win","first")
)
print(m.groupby("Chase").agg(
    AvgRuns=("Runs","mean"),
    Wins=("Win","sum"),
    WinRate=("Win","mean")
))

# 7. Top 10 bowlers by wickets
bowl = pd.read_excel("MatchResults refined .xlsx", sheet_name="Bowling")
bowl["W"] = pd.to_numeric(bowl["W"], errors="coerce")
bowl["Econ"] = pd.to_numeric(bowl["Econ"], errors="coerce")
top = bowl.groupby("Bowler").agg(
    Wickets=("W","sum"),
    Avg_Economy=("Econ","mean")
).sort_values("Wickets", ascending=False).head(10)
print(top)

# 8. Most runs through boundaries
p = bat.groupby("Player").agg(
    Runs=("R","sum"),
    Balls=("B","sum"),
    Fours=("4s","sum"),
    Sixes=("6s","sum")
)
p["BoundaryRuns"] = p["Fours"]*4 + p["Sixes"]*6
p["SR"] = 100*p["Runs"]/p["Balls"]
print(p.sort_values("BoundaryRuns", ascending=False).head(10))

# 9. Player Performance Score — Top 20
# Score = 40% Runs + 25% Strike Rate + 15% Fours + 10% Sixes + 10% Balls Faced
p = bat.groupby("Player").agg(
    Runs=("R", "sum"),
    Balls=("B", "sum"),
    Fours=("4s", "sum"),
    Sixes=("6s", "sum")
)
# Strike Rate
p["SR"] = 100 * p["Runs"] / p["Balls"]
# Performance Score
p["Score"] = (
    0.40 * (p["Runs"] / p["Runs"].max()) +
    0.25 * (p["SR"] / p["SR"].max()) +
    0.15 * (p["Fours"] / p["Fours"].max()) +
    0.10 * (p["Sixes"] / p["Sixes"].max()) +
    0.10 * (p["Balls"] / p["Balls"].max())
) * 100
# Display Top 20
top20 = p.sort_values("Score", ascending=False).head(20)
print(top20.round(2))

# 10. Top 10 All-Round Performers
# ---------- Batting ----------
bat_p = bat.groupby("Player").agg(
    Runs=("R", "sum"),
    Balls=("B", "sum"),
    Fours=("4s", "sum"),
    Sixes=("6s", "sum"),
    WinRate=("Win", "mean")
)
bat_p["SR"] = 100 * bat_p["Runs"] / bat_p["Balls"]
bat_p["BoundaryRuns"] = (
    4 * bat_p["Fours"] +
    6 * bat_p["Sixes"]
)
# ---------- Bowling ----------
bowl_p = bowl.groupby("Bowler").agg(
    Wickets=("W", "sum"),
    Economy=("Econ", "mean")
)
# ---------- Combine Batting + Bowling ----------
a = bat_p.join(bowl_p, how="inner")
# Keep players with at least 3 wickets
a = a[a["Wickets"] >= 3].copy()
# ---------- Safe Normalization ----------
def normalize(col):
    min_val = col.min()
    max_val = col.max()
    if max_val == min_val:
        return col * 0
    return (col - min_val) / (max_val - min_val)
for c in ["Runs", "SR", "BoundaryRuns", "Wickets", "WinRate"]:
    a[c + "N"] = normalize(a[c])
# Economy: lower economy is better
a["EconomyN"] = normalize(-a["Economy"])
# ---------- Match Impact Score ----------
a["Impact"] = 100 * (
    0.25 * a["RunsN"] +
    0.15 * a["SRN"] +
    0.10 * a["BoundaryRunsN"] +
    0.20 * a["WicketsN"] +
    0.15 * a["EconomyN"] +
    0.15 * a["WinRateN"]
)
# ---------- Top 10 ----------
top10 = a.sort_values(
    "Impact",
    ascending=False
).head(10)
print(top10.round(2))