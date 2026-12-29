# Superstore Sales and Profit

Looks at sales and profit by month, product category and customer segment, with interactive Plotly charts.

*Learning project: exploratory data analysis.*

## What it practises

- Creating year, month and weekday columns from dates
- Grouping and comparing totals
- Building interactive charts with Plotly

## Data

`Sample - Superstore.csv` has 9,994 order lines from 2014 to 2017. It is a widely used sample dataset, also published as [Superstore Dataset](https://www.kaggle.com/datasets/vivek468/superstore-dataset-final) on Kaggle. One repeated order line is removed.

## Results

- The fourth quarter brings in about 38% of sales.
- Furniture has a profit margin of 2.5%, compared with about 17% for the other two categories.
- Tables, bookcases and supplies lose money overall.
- Order lines with a discount above 20% lost about $135,000 in total.

![Bar chart of profit by sub-category. Copiers earn the most and tables lose the most.](../assets/superstore-profit-by-sub-category.png)

## Limitations

- This is sample data and not a real business.
- The link between discounts and losses is an association, not proof of a cause.

## How to run

Install the packages as described in the [main README](../README.md#installation), then open `ecommerce.ipynb` in Jupyter and run all cells.
