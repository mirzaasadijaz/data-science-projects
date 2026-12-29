# Data Science Projects

Eight small data analysis projects that I built to learn and practise data cleaning, exploratory data analysis and visualization with Python and Excel.

> **Educational repository.** These are learning exercises on public or sample data. They are not production applications, and none of them trains a machine learning model.

## Learning objectives

- Inspect a new dataset and find missing, repeated and impossible values
- Clean data with reusable, tested functions
- Choose charts that answer a specific question
- Write conclusions that the data supports, and state the limitations

## Projects

| Project | Question | Data | Tools |
|---|---|---|---|
| [Airbnb listings](airbnb-analysis/) | How do price, room type and borough relate? | 102,599 rows | pandas, seaborn |
| [Superstore sales](ecommerce-analysis/) | Which products make or lose money? | 9,994 rows | pandas, Plotly |
| [iPhone listings](iphone-sales-analysis/) | How are price, discount and ratings linked? | 62 rows | pandas, Plotly |
| [Movie database](netflix-analysis/) | Which genres and years stand out? | 9,827 rows | pandas, seaborn |
| [Website performance](website-performance-analysis/) | Which channels bring engaged visitors? | 3,182 rows | pandas, seaborn |
| [Zomato restaurants](zomato-analysis/) | Do online orders go with better ratings? | 148 rows | pandas, seaborn |
| [Google Trends](google-trends-analysis/) | Where is interest in data science highest? | Live requests | pytrends, Plotly |
| [Excel sales dashboard](excel-sales-dashboard/) | Who is closest to the sales target? | 141 rows | Excel, VBA |

## Selected results

Every number comes from the saved notebook outputs.

- **Superstore:** Furniture sells almost as much as the other categories but has a profit margin of only 2.5%. Tables, bookcases and supplies lose money.
- **Website:** Referral visitors have the highest engagement rate of the large channels (67%), although Organic Social brings the most sessions.
- **Movies:** Drama is the most common genre, listed for 38% of the movies. The file has more movies from 2021 than from any other year.
- **Airbnb:** Median prices are almost the same for every room type, which suggests that the price column is synthetic.

| Superstore: profit by sub-category | Website: engagement by channel |
|---|---|
| ![Bar chart of profit by sub-category. Copiers earn the most and tables lose the most.](assets/superstore-profit-by-sub-category.png) | ![Box plot of hourly engagement rate. Referral is highest and Direct is lowest.](assets/website-engagement-by-channel.png) |

## Repository structure

```text
airbnb-analysis/               One folder per project, with its
ecommerce-analysis/            notebook, data file and README
excel-sales-dashboard/
google-trends-analysis/
iphone-sales-analysis/
netflix-analysis/
website-performance-analysis/
zomato-analysis/
src/ds_projects/loaders.py     Loading and cleaning functions used by the notebooks
tests/                         Unit tests and data checks
assets/                        Charts exported from the notebooks
```

## Installation

You need Python 3.12 or newer. The saved results were made with Python 3.13.

```bash
git clone https://github.com/mirzaasadijaz/data-science-projects.git
cd data-science-projects
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

The Google Trends notebook needs one more package:

```bash
pip install -e ".[trends]"
```

All datasets are included, so there is nothing to download. The Airbnb file is zipped, and the notebook reads it without extracting it.

## Usage

```bash
jupyter lab
```

Open a notebook and choose **Run > Run All Cells**. To run one from the command line and save its results:

```bash
jupyter execute --inplace "zomato-analysis/zomato.ipynb"
```

GitHub cannot show interactive Plotly charts, so the saved notebooks also contain images of them, except for the world map in the Google Trends notebook. To keep the images when you run a notebook again, set `PLOTLY_RENDERER=plotly_mimetype+png` first. This needs Google Chrome.

The cleaning functions also work outside the notebooks:

```python
from ds_projects import load_superstore

orders = load_superstore("ecommerce-analysis/Sample - Superstore.csv")
print(orders.groupby("Category")["Profit"].sum())
```

No random numbers are used, so no seed is needed. No project needs an API key or password.

## Tests

```bash
pytest
ruff check .
```

The tests cover the cleaning functions, check the main results against the supplied data, and confirm that the saved notebooks were run from top to bottom without errors. They take a few seconds.

## Limitations

- The analyses describe the data. They do not prove causes, and there are no statistical tests or models.
- Several datasets are samples, small extracts or partly synthetic. Each project README explains what this means for its results.
- The Google Trends notebook depends on an unmaintained library, so it may stop working.

## Data sources

The project READMEs name the source of each dataset where it is known. The datasets belong to their publishers, so check their licences before you use the data elsewhere.

## Author

**Asad Ijaz** · [github.com/mirzaasadijaz](https://github.com/mirzaasadijaz)
