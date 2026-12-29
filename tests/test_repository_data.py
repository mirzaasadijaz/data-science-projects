"""Checks that the supplied data and notebooks support the results in the READMEs."""

import json
from pathlib import Path

import pandas as pd
import pytest

import ds_projects

ROOT = Path(__file__).resolve().parents[1]
NOTEBOOKS = sorted(ROOT.glob("*-analysis/*.ipynb"))


def test_airbnb_data():
    df = ds_projects.load_airbnb(ROOT / "airbnb-analysis/air_bnb_data.zip")
    assert len(df) == 102_058
    assert df["neighbourhood group"].nunique() == 5
    assert df["last review"].max() < pd.Timestamp("2023-01-01")
    assert (df["service fee"] / df["price"]).median() == pytest.approx(0.2, abs=0.01)


def test_superstore_data():
    df = ds_projects.load_superstore(ROOT / "ecommerce-analysis/Sample - Superstore.csv")
    profit = df.groupby("Sub-Category")["Profit"].sum()
    assert len(df) == 9_993
    assert set(profit.index[profit < 0]) == {"Tables", "Bookcases", "Supplies"}


def test_movie_data():
    df = ds_projects.load_movies(ROOT / "netflix-analysis/mymoviedb.csv")
    assert len(df) == 9_827
    assert df["Release_Year"].value_counts().idxmax() == 2021
    assert df.explode("Genre")["Genre"].value_counts().idxmax() == "Drama"


def test_small_datasets():
    assert len(ds_projects.load_iphones(ROOT / "iphone-sales-analysis/apple_products.csv")) == 62
    restaurants = ds_projects.load_restaurants(ROOT / "zomato-analysis/Zomato data .csv")
    assert len(restaurants) == 148
    assert restaurants["rate"].between(0, 5).all()


def test_website_data_is_consistent():
    df = ds_projects.load_website_traffic(ROOT / "website-performance-analysis/data-export (1).csv")
    assert len(df) == 3_182
    assert not df.duplicated(["channel group", "Date Hour"]).any()
    pd.testing.assert_series_equal(
        df["Engaged sessions"] / df["Sessions"], df["Engagement rate"], check_names=False
    )


@pytest.mark.filterwarnings("ignore:Slicer List extension")
def test_excel_dashboard_totals():
    df = pd.read_excel(ROOT / "excel-sales-dashboard/Dashboard1.xlsm", sheet_name="Raw Data")
    assert len(df) == 141
    assert (df[["Day1", "Day2", "Day3", "Day4", "Day5"]].sum(axis=1) == df["Total Sales"]).all()


@pytest.mark.parametrize("path", NOTEBOOKS, ids=lambda path: path.parent.name)
def test_notebook_was_run_in_order_without_errors(path):
    cells = [cell for cell in json.loads(path.read_text(encoding="utf-8"))["cells"] if cell["cell_type"] == "code"]
    assert [cell["execution_count"] for cell in cells] == list(range(1, len(cells) + 1))
    assert not [out for cell in cells for out in cell["outputs"] if out["output_type"] == "error"]
