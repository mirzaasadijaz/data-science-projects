# Zomato Restaurants

Looks at restaurant types, ratings, votes, costs and online ordering in a small Zomato extract.

*Learning project: exploratory data analysis.*

## What it practises

- Converting ratings such as `4.1/5` to numbers
- Comparing totals with typical values
- Box plots and heatmaps

## Data

`Zomato data .csv` has 148 rows and 7 columns. The original source was not recorded. The costs are assumed to be in Indian rupees.

## Results

- Dining is the most common type (110 of 148).
- Dining restaurants have the most votes in total, but the lowest median per restaurant.
- Restaurants that accept online orders have a median rating of 3.9, compared with 3.4 for the others.
- The most common cost for two people is 300.

![Box plot of rating by online ordering. Restaurants that accept online orders have higher ratings.](../assets/zomato-rating-by-online-ordering.png)

## Limitations

- With 148 rows, small groups are not reliable. Only 7 rows are buffets and 8 offer table booking.
- The rating difference is an association. It does not show that online ordering improves ratings.
- The file has no location or cuisine column.

## How to run

Install the packages as described in the [main README](../README.md#installation), then open `zomato.ipynb` in Jupyter and run all cells.
