# iPhone Listings on Flipkart

Compares prices, discounts and customer ratings of iPhones listed on the Indian online shop Flipkart.

*Learning project: exploratory data analysis.*

## What it practises

- Sorting and grouping a small dataset
- Noticing when rows are not independent
- Scatter plots with trend lines

## Data

`apple_products.csv` has 62 listings and 11 columns. It matches [Apple iPhone Data](https://www.kaggle.com/datasets/komalkhetlani/apple-iphone-data) on Kaggle. Prices are in Indian rupees.

## Results

- The iPhone SE has the most ratings (95,909), followed by the iPhone XR and iPhone 11.
- Star ratings are all between 4.5 and 4.7. The iPhone 11 Pro Max has 4.7.
- Sale prices run from ₹29,999 to ₹140,900.
- Cheaper phones and phones with larger discounts have more ratings.

![Bar chart of ratings by model. The iPhone SE is first, then the iPhone XR and iPhone 11.](../assets/iphone-ratings-by-model.png)

## Limitations

- **The file has no sales figures**, despite the folder name. The number of ratings is only a rough sign of popularity.
- Variants of a phone share the same rating count, so the 62 rows contain only 19 different pairs of rating and review counts.

## How to run

Install the packages as described in the [main README](../README.md#installation), then open `iPhone Sales Analysis.ipynb` in Jupyter and run all cells.
