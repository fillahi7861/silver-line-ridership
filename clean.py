import pandas as pd

df = pd.read_csv("Boardings_by_Month_Full_Data_data.csv",
                 encoding="utf-8-sig", thousands=",")
df["Date"] = pd.to_datetime(df["Date"], format="%m/%d/%Y %I:%M:%S %p")

# Total entries per station per day (do not drop duplicate rows)
daily = df.groupby(["Station Name", "Date", "DAY_TYPE"],
                   as_index=False)["Entries"].sum()
daily["Month"] = daily["Date"].dt.to_period("M")

# Average day in each month, by station and day type
monthly = daily.groupby(["Station Name", "Month", "DAY_TYPE"],
                        as_index=False)["Entries"].mean()
monthly.to_csv("monthly_by_station.csv", index=False)
print("Saved", len(monthly), "rows to monthly_by_station.csv")
