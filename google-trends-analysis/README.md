# Google Search Interest in Data Science

Requests data from Google Trends to compare interest in "data science" between countries, over time and with related terms.

*Learning project: exploratory data analysis.*

## What it practises

- Requesting live data with a Python library
- Reading relative values correctly
- Reshaping a table for a line chart

## Data

Google Trends, through [pytrends](https://github.com/GeneralMills/pytrends). This unofficial library is no longer maintained, and requests may fail with error 429 (too many requests). No API key is needed.

## Results

The saved results were requested on 29 December 2026 and cover the twelve months before that date:

- Singapore (100) and South Korea (85) show the highest relative interest. Pakistan scores 46.
- "Machine learning" has the highest interest of the five compared terms in every week.
- Interest in all five terms fell sharply between mid-September and October 2026. The cause was not investigated.

![Line chart of weekly interest in data science, with a peak in September 2026 and a sharp fall after it.](../assets/google-trends-data-science.png)

## Limitations

- A new run returns the last twelve months at that time, so the numbers will differ.
- Values are relative to the highest point in each request. They are not search counts.

## How to run

Install the packages as described in the [main README](../README.md#installation), including `pip install -e ".[trends]"`. Then open `Google Search Analysis.ipynb` in Jupyter and run all cells.
