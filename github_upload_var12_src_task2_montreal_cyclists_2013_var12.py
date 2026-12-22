import matplotlib.pyplot as plt
import pandas as pd

YEAR = 2013
INPUT_CSV = "data/comptage_velos_2013_var12.csv"
CHART_FILE = "montreal_2013_dynamics_var12.png"


def main() -> None:
    df = pd.read_csv(INPUT_CSV, sep=";")
    print(df.head())
    print(df.info())
    print(df.describe())

    path_cols = [
        "Berri",
        "Maisonneuve_1",
        "Maisonneuve_2",
        "Rachel",
        "Pont_Jacques_Cartier",
    ]
    totals = df[path_cols].sum()
    print(f"Загальна кількість за {YEAR} рік:", int(totals.sum()))

    top3 = totals.sort_values(ascending=False).head(3).index.tolist()
    for col in top3:
        best = df.loc[df[col].idxmax()]
        print(f"{col}: пік у місяці {int(best['Month'])} ({best['Month_Name']}) — {int(best[col])}")

    selected_path = top3[0]
    monthly = (
        df.groupby(["Month", "Month_Name"])[selected_path]
        .sum()
        .reset_index()
        .sort_values("Month")
    )

    plt.figure(figsize=(9, 4.5))
    plt.plot(monthly["Month_Name"], monthly[selected_path], marker="o", linewidth=2)
    plt.title(f"Динаміка велосипедистів — {selected_path} ({YEAR})")
    plt.xlabel("Місяць")
    plt.ylabel("Кількість велосипедистів")
    plt.grid(True, linestyle="--", alpha=0.5)
    plt.tight_layout()
    plt.savefig(CHART_FILE, dpi=150)


if __name__ == "__main__":
    main()
