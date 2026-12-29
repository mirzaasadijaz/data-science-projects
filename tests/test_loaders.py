"""Unit tests for the cleaning functions, using small made-up tables."""

import pandas as pd
import pytest

from ds_projects.loaders import (
    load_airbnb,
    load_iphones,
    load_movies,
    load_superstore,
    load_website_traffic,
    parse_currency,
    parse_rating,
    require_columns,
    weighted_mean,
)

AIRBNB_ROW = {
    "id": 1, "neighbourhood group": "Brooklyn", "room type": "Private room", "price": "$1,060 ",
    "service fee": "$212 ", "last review": "10/19/2021", "reviews per month": 0.5, "number of reviews": 9,
    "minimum nights": 3, "availability 365": 100, "license": None, "house_rules": None,
}


def write_csv(path, rows, **kwargs):
    pd.DataFrame(rows).to_csv(path, index=False, **kwargs)
    return path


def test_parse_currency_handles_symbols_and_missing_values():
    result = parse_currency(pd.Series(["$1,060 ", "$50", None]))
    assert result.iloc[:2].tolist() == [1060.0, 50.0]
    assert pd.isna(result.iloc[2])


def test_parse_rating_turns_text_without_a_score_into_missing():
    result = parse_rating(pd.Series(["4.1/5", "3.8 /5", "NEW", "-", None]))
    assert result.iloc[:2].tolist() == [4.1, 3.8]
    assert result.iloc[2:].isna().all()


def test_require_columns_names_what_is_missing():
    with pytest.raises(ValueError, match="price, city"):
        require_columns(pd.DataFrame({"id": [1]}), ["id", "price", "city"])


def test_airbnb_service_fee_is_not_a_copy_of_price(tmp_path):
    df = load_airbnb(write_csv(tmp_path / "a.csv", [AIRBNB_ROW]))
    assert (df.loc[0, "price"], df.loc[0, "service fee"]) == (1060.0, 212.0)


def test_airbnb_removes_duplicates_and_fixes_borough_names(tmp_path):
    rows = [AIRBNB_ROW, AIRBNB_ROW, AIRBNB_ROW | {"id": 2, "neighbourhood group": "brookln"}]
    df = load_airbnb(write_csv(tmp_path / "a.csv", rows))
    assert df["neighbourhood group"].tolist() == ["Brooklyn", "Brooklyn"]


def test_airbnb_impossible_values_become_missing(tmp_path):
    bad = {"id": 2, "minimum nights": -10, "availability 365": 3677, "last review": "6/16/2058"}
    df = load_airbnb(write_csv(tmp_path / "a.csv", [AIRBNB_ROW, AIRBNB_ROW | bad]))
    columns = ["minimum nights", "availability 365", "last review"]
    assert df.loc[0, columns].notna().all()
    assert df.loc[1, columns].isna().all()


def test_airbnb_missing_review_date_is_not_filled(tmp_path):
    never = {"id": 2, "last review": None, "reviews per month": None, "number of reviews": 0}
    df = load_airbnb(write_csv(tmp_path / "a.csv", [AIRBNB_ROW, AIRBNB_ROW | never]))
    assert pd.isna(df.loc[1, "last review"])
    assert df.loc[1, "reviews per month"] == 0


def test_superstore_ignores_row_id_when_dropping_duplicates(tmp_path):
    row = {
        "Row ID": 1, "Order Date": "11/8/2016", "Ship Date": "11/11/2016", "Segment": "Consumer",
        "Category": "Furniture", "Sub-Category": "Chairs", "Sales": 10.0, "Profit": 1.0, "Postal Code": 1040,
    }
    df = load_superstore(write_csv(tmp_path / "s.csv", [row, row | {"Row ID": 2}]))
    assert len(df) == 1
    assert df.loc[0, ["Order Year", "Order Month", "Postal Code"]].tolist() == [2016, 11, "01040"]


def test_movies_keep_one_row_each_and_hide_unrated_scores(tmp_path):
    rows = [
        {"Release_Date": "2021-12-15", "Title": "A", "Popularity": 5.0, "Vote_Count": 10, "Vote_Average": 8.3,
         "Genre": "Action, Drama"},
        {"Release_Date": "2020-01-01", "Title": "B", "Popularity": 1.0, "Vote_Count": 0, "Vote_Average": 0.0,
         "Genre": "Drama"},
    ]
    df = load_movies(write_csv(tmp_path / "m.csv", rows, lineterminator="\r\n"))
    assert df["Genre"].tolist() == [["Action", "Drama"], ["Drama"]]
    assert df["Release_Year"].tolist() == [2021, 2020]
    assert df["Vote_Average"].isna().tolist() == [False, True]


@pytest.mark.parametrize(
    ("name", "model"),
    [
        ("APPLE iPhone 11 Pro Max (Gold, 64 GB)", "iPhone 11 Pro Max"),
        ("Apple iPhone XR ((PRODUCT)RED, 128 GB) (Includes EarPods)", "iPhone XR"),
    ],
)
def test_iphone_model_name(tmp_path, name, model):
    row = {"Product Name": name, "Sale Price": 1, "Mrp": 1, "Discount Percentage": 0, "Number Of Ratings": 1,
           "Number Of Reviews": 1, "Star Rating": 4.5}
    assert load_iphones(write_csv(tmp_path / "i.csv", [row])).loc[0, "Model"] == model


def test_website_traffic_skips_comment_and_reads_hour(tmp_path):
    path = tmp_path / "w.csv"
    path.write_text(
        "# ------,,,,,,\n"
        "Session primary channel group (Default channel group),Date + hour (YYYYMMDDHH),Users,Sessions,"
        "Engaged sessions,Average engagement time per session,Engagement rate\n"
        "Direct,2024041623,237,300,144,47.5,0.48\n"
    )
    df = load_website_traffic(path)
    assert df.loc[0, "Date Hour"] == pd.Timestamp("2024-04-16 23:00")
    assert (df.loc[0, "Hour"], df.loc[0, "Sessions"]) == (23, 300)


def test_weighted_mean_uses_weights_and_skips_missing_values():
    df = pd.DataFrame({"group": ["a", "a", "a"], "value": [10.0, 20.0, None], "weight": [1, 3, 100]})
    assert weighted_mean(df, "value", "weight", "group")["a"] == 17.5
