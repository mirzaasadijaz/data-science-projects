"""Load and clean the datasets used in the notebooks.

Each loader takes the path of a data file, checks that the expected columns are
there, and returns a cleaned DataFrame. Values that cannot be right are set to
missing rather than guessed, so that they do not distort charts or averages.
"""

from __future__ import annotations

from collections.abc import Iterable
from pathlib import Path

import pandas as pd

BOROUGH_CORRECTIONS = {"brookln": "Brooklyn", "manhatan": "Manhattan"}

GA4_COLUMN_NAMES = {
    "Session primary channel group (Default channel group)": "channel group",
    "Date + hour (YYYYMMDDHH)": "Date Hour",
}


def require_columns(df: pd.DataFrame, columns: Iterable[str]) -> None:
    """Raise ``ValueError`` if any of ``columns`` is not in ``df``."""
    missing = [column for column in columns if column not in df.columns]
    if missing:
        raise ValueError(f"Missing expected column(s): {', '.join(missing)}")


def parse_currency(values: pd.Series) -> pd.Series:
    """Convert text such as ``"$1,060 "`` to floats, keeping missing values."""
    return values.astype("string").str.replace(r"[$,\s]", "", regex=True).astype("Float64").astype(float)


def parse_rating(values: pd.Series) -> pd.Series:
    """Convert ratings such as ``"4.1/5"`` to floats.

    Entries without a number, such as ``"NEW"`` or ``"-"``, become missing.
    """
    score = values.astype("string").str.split("/").str[0].str.strip()
    return pd.to_numeric(score, errors="coerce").astype(float)


def load_airbnb(path: str | Path, latest_review: str = "2022-12-31") -> pd.DataFrame:
    """Load the New York City Airbnb listings from a CSV file or a zipped CSV.

    Reviews dated after ``latest_review`` are treated as data-entry errors. In the
    supplied file almost every review is from May 2022 or earlier, and five rows
    have later dates that run up to 2058.
    """
    df = pd.read_csv(path, low_memory=False)
    require_columns(
        df,
        ["neighbourhood group", "room type", "price", "service fee", "last review",
         "reviews per month", "number of reviews", "minimum nights", "availability 365"],
    )
    df = df.drop(columns=["license", "house_rules"], errors="ignore").drop_duplicates()

    df["price"] = parse_currency(df["price"])
    df["service fee"] = parse_currency(df["service fee"])
    df["neighbourhood group"] = df["neighbourhood group"].replace(BOROUGH_CORRECTIONS)

    last_review = pd.to_datetime(df["last review"], format="%m/%d/%Y", errors="coerce")
    df["last review"] = last_review.where(last_review <= pd.Timestamp(latest_review))
    # A listing that was never reviewed has a review rate of zero. Other gaps stay missing.
    never_reviewed = df["number of reviews"].eq(0) & df["reviews per month"].isna()
    df.loc[never_reviewed, "reviews per month"] = 0.0

    df["minimum nights"] = df["minimum nights"].where(df["minimum nights"].between(1, 365))
    df["availability 365"] = df["availability 365"].where(df["availability 365"].between(0, 365))
    return df.reset_index(drop=True)


def load_superstore(path: str | Path) -> pd.DataFrame:
    """Load the Superstore orders, drop repeated order lines and add date parts."""
    df = pd.read_csv(path, encoding="latin-1", dtype={"Postal Code": "string"})
    require_columns(
        df, ["Row ID", "Order Date", "Ship Date", "Segment", "Category", "Sub-Category", "Sales", "Profit"]
    )
    df = df.drop_duplicates(subset=[column for column in df.columns if column != "Row ID"])
    for column in ("Order Date", "Ship Date"):
        df[column] = pd.to_datetime(df[column], format="%m/%d/%Y")
    # Leading zeros were lost in the source file, for example 01040 became 1040.
    df["Postal Code"] = df["Postal Code"].str.zfill(5)
    df["Order Year"] = df["Order Date"].dt.year
    df["Order Month"] = df["Order Date"].dt.month
    df["Order Day of Week"] = df["Order Date"].dt.day_of_week
    return df.reset_index(drop=True)


def load_movies(path: str | Path) -> pd.DataFrame:
    """Load the movie table with one row per movie.

    ``Genre`` becomes a list of genres. A ``Vote_Average`` of a movie with no votes
    is a placeholder rather than a score, so it becomes missing.
    """
    df = pd.read_csv(path, lineterminator="\n")
    df.columns = df.columns.str.strip()  # a Windows line ending would stay on the last name
    require_columns(df, ["Release_Date", "Title", "Popularity", "Vote_Count", "Vote_Average", "Genre"])
    df = df.drop(columns=["Overview", "Original_Language", "Poster_Url"], errors="ignore")
    df["Release_Year"] = pd.to_datetime(df["Release_Date"]).dt.year
    df["Vote_Average"] = df["Vote_Average"].where(df["Vote_Count"] > 0)
    df["Genre"] = df["Genre"].str.strip().str.split(r",\s*", regex=True)
    return df.drop(columns="Release_Date")


def load_restaurants(path: str | Path) -> pd.DataFrame:
    """Load the Zomato restaurants and convert ratings to numbers."""
    df = pd.read_csv(path)
    require_columns(
        df,
        ["name", "online_order", "book_table", "rate", "votes", "approx_cost(for two people)", "listed_in(type)"],
    )
    df["rate"] = parse_rating(df["rate"])
    return df


def load_iphones(path: str | Path) -> pd.DataFrame:
    """Load the Flipkart iPhone listings and add the product line to each one.

    The line is the name without its brand, colour and storage, for example
    ``"iPhone 11 Pro Max"``.
    """
    df = pd.read_csv(path)
    require_columns(
        df,
        ["Product Name", "Sale Price", "Mrp", "Discount Percentage", "Number Of Ratings",
         "Number Of Reviews", "Star Rating"],
    )
    df["Model"] = (
        df["Product Name"]
        .str.replace(r"\s*\(.*$", "", regex=True)
        .str.replace(r"^apple\s+", "", case=False, regex=True)
        .str.strip()
    )
    return df


def load_website_traffic(path: str | Path) -> pd.DataFrame:
    """Load a Google Analytics 4 export of hourly traffic by channel.

    The export starts with a comment line, so the column names are on line two.
    """
    df = pd.read_csv(path, comment="#").rename(columns=GA4_COLUMN_NAMES)
    require_columns(
        df,
        ["channel group", "Date Hour", "Users", "Sessions", "Engaged sessions",
         "Average engagement time per session", "Engagement rate"],
    )
    df["Date Hour"] = pd.to_datetime(df["Date Hour"].astype(str), format="%Y%m%d%H")
    df["Hour"] = df["Date Hour"].dt.hour
    return df


def weighted_mean(df: pd.DataFrame, value: str, weight: str, by: str) -> pd.Series:
    """Average ``value`` within each ``by`` group, weighting rows by ``weight``."""
    weights = df[weight].where(df[value].notna())
    total = (df[value] * weights).groupby(df[by]).sum()
    return (total / weights.groupby(df[by]).sum()).rename(value)
