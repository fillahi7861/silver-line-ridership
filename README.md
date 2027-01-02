# Silver Line Ridership Explorer and Forecast

How has ridership at the Silver Line stations in Loudoun and Fairfax changed since the November 2022 extension, and can a machine learning model predict it better than a simple seasonal guess?

![Average weekday entries by station](average_weekday_entries_by_station.png)

## Key Findings

- From June 2024 to June 2026, average weekday entries grew at all 11 stations.
- Loudoun Gateway grew fastest (59%), followed by Ashburn (50%).
- McLean shows an unusual one-month spike in June 2023 that I have not yet explained, so growth is measured from June 2024.
- Across the full period, Tysons averaged more entries on Saturdays than on weekdays, and Dulles Airport averaged more on Sundays than on weekdays.

*Growth is measured as a percentage of each station's starting ridership. Loudoun Gateway is the least used station, so adding about 220 daily riders was enough to give it the highest growth rate, even though busier stations gained more riders.*
![Average daily entries by day type](average_daily_entries_by_day_type.png)

## Forecast
A linear regression model predicts each station's average weekday entries using the same month last year, a time trend, the month and the station. It was trained on data through May 2026 and tested on June to November 2026.

| Method | Mean absolute error (entries per weekday) |
|---|---|
| Same month last year | 188 |
| Linear regression | 104 |

The model cut average error by about 45%. This is a small test (six months), and each prediction uses the actual figure from 12 months earlier.

### 2027 Observations

- The model expects every station to be lowest in January and to peak around June.
- Tysons stays the busiest station, reaching about 3,400 weekday entries in June.
- Loudoun Gateway remains the least used, ranging from about 440 to 890.
- These estimates are untested, and are likely too high for some smaller stations such as Loudoun Gateway.

![Estimated average weekday entries for 2027](forecast_2027.png)

## Conclusion

**How has ridership changed?** Ridership has generally grown since the extension opened. From June 2024 to June 2026, average weekday entries rose at all 11 stations, with gains ranging from about 17% at Dulles Airport and Spring Hill to 59% at Loudoun Gateway. Tysons ended the period as one of the busiest stations, while Loudoun Gateway remained the least used.

**Can machine learning beat a simple seasonal guess?** In this test, yes. Linear regression had an average error of 104 entries per weekday, compared with 188 for using the same month last year. That is about 45% lower, though it was tested on only six months.


## Data

Source: [WMATA Ridership Data Portal](https://www.wmata.com/initiatives/ridership-portal/), Metrorail Ridership Summary.

- Stations: Ashburn, Loudoun Gateway, Dulles Airport, Innovation Center, Herndon, Reston Town Center, Wiehle-Reston East, Spring Hill, Greensboro, Tysons, McLean
- Dates: December 2022 to November 2026
- Filters: Holiday = No, July 4th Special service excluded
- Entries include tapped and non-tapped riders

### Limitations

- Non-tapped entries were not recorded in December 2022, so part of the early growth reflects a change in counting.
- Holidays are excluded.
- The model does not account for events such as severe weather or government shutdowns.

## How to run

1. On the dashboard, open **Avg Daily Entries by Month** and apply the filters above.
2. Choose **Download > Data > Full Data**. Include Date, Station Name, DAY_TYPE and Entries, then download.
3. Save the file in this folder as `Boardings_by_Month_Full_Data_data.csv`.
4. Run:

```
python -m pip install pandas plotly scikit-learn nbformat jupyter
python clean.py
```

5. Open `analysis.ipynb` and click **Run All**.

The raw CSV is not included because of its size.

## Azure
I also ran the analysis and forecast in Azure Machine Learning.

![Notebook running in Azure Machine Learning](azure_run.png)

## Tools

Python, Pandas, Plotly, scikit-learn, Jupyter
