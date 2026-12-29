# Website Traffic and Engagement

Compares traffic channels, busy hours and engagement on a website.

*Learning project: exploratory data analysis.*

## What it practises

- Cleaning a Google Analytics 4 export
- Weighting averages correctly
- Reading time series and heatmaps

## Data

`data-export (1).csv` has 3,182 rows, one for each hour and channel, from 6 April to 3 May 2024. It holds totals only and no information about individual visitors. The same export is used in this [public tutorial](https://amanxai.com/2024/05/06/website-performance-analysis-using-python/).

## Results

- Organic Social brings the most sessions (60,627 of 162,895).
- Referral has the highest engagement rate of the large channels (67%), and Direct the lowest (46%).
- 19:00 is the busiest hour.
- Busy hours have only a slightly higher engagement rate (correlation 0.27).

![Box plot of hourly engagement rate. Referral is highest and Direct is lowest.](../assets/website-engagement-by-channel.png)

## Limitations

- Four weeks of data cannot show seasonal changes.
- Unique users cannot be calculated from hourly totals.
- Email (3 sessions) and Organic Video (141 sessions) are too small to judge.

## How to run

Install the packages as described in the [main README](../README.md#installation), then open `Website Performance Analysis.ipynb` in Jupyter and run all cells.
