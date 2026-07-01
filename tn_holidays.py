import pandas as pd

def get_holidays(year):
    """
    Read Tamil Nadu Government holidays from CSV.
    """

    try:
        df = pd.read_csv("tn_holidays.csv")

        df["Date"] = pd.to_datetime(df["Date"])

        df = df[df["Date"].dt.year == year]

        return set(df["Date"].dt.date)

    except FileNotFoundError:
        print("tn_holidays.csv not found.")
        return set()

    except Exception as e:
        print("Holiday Error:", e)
        return set()