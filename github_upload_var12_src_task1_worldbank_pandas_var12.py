import pandas as pd
import requests

BASE_URL = "https://api.worldbank.org/v2"
COUNTRY = "UA"
INDICATOR = "SP.DYN.LE00.IN"
INPUT_CSV = "data/life_expectancy_ukraine_1991_2019.csv"
OUTPUT_CSV = "output_pr8_task1_var12.csv"


def fetch_indicator(indicator_code: str) -> dict[int, float]:
    url = (
        f"{BASE_URL}/country/{COUNTRY}/indicator/{indicator_code}"
        f"?date=1991:2019&format=json&per_page=100"
    )
    resp = requests.get(url, timeout=15)
    resp.raise_for_status()
    payload = resp.json()
    return {
        int(row["date"]): float(row["value"])
        for row in payload[1]
        if row.get("value") is not None
    }


def main() -> None:
    df = pd.read_csv(INPUT_CSV, sep=";")
    print(df.head(3))
    print(df.dtypes)
    print(df.shape)
    print(df.info())
    print(df.describe())

    try:
        df["Population_total"] = df["Year"].map(fetch_indicator("SP.POP.TOTL"))
        df["GDP_per_capita_USD"] = df["Year"].map(fetch_indicator("NY.GDP.PCAP.CD"))
    except Exception as exc:
        print(f"API fallback ({exc}): додаткові стовпці не оновлено.")

    col_le = "Life expectancy at birth, total (years)"
    df["Year"] = df["Year"].astype(int)
    df[col_le] = df[col_le].astype(float)
    df["Decade"] = (df["Year"] // 10) * 10

    filtered_df = df[df[col_le] >= 70.0].copy()
    sorted_df = df.sort_values(by=col_le, ascending=False)

    grouped = (
        df.groupby("Decade")[col_le]
        .agg(mean="mean", min="min", max="max", count="count")
        .round(3)
    )
    print(grouped)
    print("Унікальних десятиліть:", df["Decade"].nunique())
    print("Рядків >= 70:", len(filtered_df))

    sorted_df.to_csv(OUTPUT_CSV, sep=";", index=False)


if __name__ == "__main__":
    main()
