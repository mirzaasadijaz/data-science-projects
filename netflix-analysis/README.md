# Movie Genres, Votes and Popularity

Explores genres, vote averages, popularity and release years in a movie database.

*Learning project: exploratory data analysis.*

## What it practises

- Splitting a column that holds several values
- Grouping numbers into quartiles
- Keeping movie counts and genre counts apart

## Data

`mymoviedb.csv` has 9,827 movies and 9 columns. It matches the [9000+ Movies Dataset](https://www.kaggle.com/datasets/disham993/9000-movies-dataset) on Kaggle, which was collected from TMDB (The Movie Database).

## Results

- Drama is the most common genre, listed for 38% of the movies.
- Drama also has the largest share of the top group by vote average (about 20% of the genre labels in that group).
- *Spider-Man: No Way Home* has the highest popularity score.
- 2021 is the release year with the most movies (714).

![Line chart of movies by release year. The count rises over time and peaks in 2021.](../assets/movies-by-release-year.png)

## Limitations

- **The data does not say which movies are on Netflix**, despite the folder name.
- The file is a selection, so yearly counts do not measure how many movies were made.
- Vote averages are not weighted by the number of votes.

## How to run

Install the packages as described in the [main README](../README.md#installation), then open `movies.ipynb` in Jupyter and run all cells.
