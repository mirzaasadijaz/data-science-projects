# New York City Airbnb Listings

Cleans a messy table of Airbnb listings and looks at price, room type, borough and review dates.

*Learning project: exploratory data analysis.*

## What it practises

- Finding repeated rows, misspellings and impossible values
- Converting text prices and dates
- Checking whether a dataset looks realistic

## Data

`air_bnb_data.zip` contains one CSV with 102,599 rows and 26 columns. It matches [Airbnb Open Data](https://www.kaggle.com/datasets/arianazmoudeh/airbnbopendata) on Kaggle. After cleaning, 102,058 rows remain.

## Results

- Manhattan and Brooklyn hold more than 80% of the listings.
- Entire homes and private rooms make up almost all listings.
- The median price is between $623 and $652 for every room type.

![Box plot of price by room type. All four room types have nearly the same distribution.](../assets/airbnb-price-by-room-type.png)

## Limitations

- Prices are spread evenly from $50 to $1,200, and the service fee is always about 20% of the price. Both suggest synthetic values, so the price results say nothing reliable about the real market.
- Each listing has only the date of its last review. The data cannot show how reviews grew over time.

## How to run

Install the packages as described in the [main README](../README.md#installation), then open `air bnb.ipynb` in Jupyter and run all cells.
