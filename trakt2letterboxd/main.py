import argparse
import csv
import json
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Any, Optional


@dataclass
class Media:
    Title: Optional[str]
    Year: Optional[int]
    traktID: Optional[int]
    imdbID: Optional[str]
    tmdbID: Optional[int]


@dataclass
class Movie(Media):
    WatchedDate: Optional[str]


@dataclass
class Episode(Media):
    tvdbID: Optional[int]
    Season: Optional[int]
    Episode: Optional[int]
    EpisodeTitle: Optional[str]
    WatchedDate: Optional[str]
    episode_traktID: Optional[int]
    episode_imdbID: Optional[str]
    episode_tmdbID: Optional[int]
    episode_tvdbID: Optional[int]


def load_json(input_file: Path) -> list[dict[str, Any]]:
    """
    Loads the specified json file and returns it
    """
    try:
        return json.loads(input_file.read_text(encoding="utf-8"))
    except json.JSONDecodeError as e:
        print(f"Error decoding JSON: {e}")
        return []


def filter_json(json_data) -> tuple[list[Movie], list[Episode]]:
    """
    For each entry in the json file, splits it into episodes and movies and returns list of data for each
    """
    movies: list[Movie] = []
    episodes: list[Episode] = []
    for entry in json_data:
        entry_type = entry.get("type")
        if entry_type == "movie":
            movies.append(make_movie(entry))
        elif entry_type == "episode":
            episodes.append(make_episode(entry))

    return movies, episodes


def make_movie(entry) -> Movie:
    """
    Converts a json entry into a movie
    """
    movie_data = entry.get("movie", {})
    ids = movie_data.get("ids", {})
    return Movie(
        Title=movie_data.get("title"),
        WatchedDate=entry.get("watched_at", "")[:10],
        Year=movie_data.get("year"),
        traktID=ids.get("trakt"),
        imdbID=ids.get("imdb"),
        tmdbID=ids.get("tmdb"),
    )


def make_episode(entry) -> Episode:
    """
    Converts a json entry for an epsiode into a dictionary with specified keys
    """
    episode_data = entry.get("episode", {})
    episode_ids = episode_data.get("ids", {})
    show_data = entry.get("show", {})
    show_ids = show_data.get("ids", {})
    return Episode(
        Title=show_data.get("title"),
        Season=episode_data.get("season"),
        Episode=episode_data.get("episode"),
        EpisodeTitle=episode_data.get("title"),
        WatchedDate=entry.get("watched_at", "")[:10],
        Year=show_data.get("year"),
        episode_traktID=episode_ids.get("trakt"),
        episode_imdbID=episode_ids.get("imdb"),
        episode_tmdbID=episode_ids.get("tmdb"),
        episode_tvdbID=episode_ids.get("tvdb"),
        traktID=show_ids.get("trakt"),
        imdbID=show_ids.get("imdb"),
        tmdbID=show_ids.get("tmdb"),
        tvdbID=show_ids.get("tvdb"),
    )


def write_CSV(data: list, output_file: Path) -> None:
    """
    Writes CSV from list of dataclasses, assumes all of same type
    If the output_file exists then appends
    If output_file does not exist creates it with Header form keys of first entry
    """
    if not data:
        return
    mode = "a" if output_file.exists() else "w"

    fieldnames = list(asdict(data[0]).keys())

    with output_file.open(mode=mode, newline="") as f:
        writer = csv.DictWriter(f, fieldnames, quoting=csv.QUOTE_NONNUMERIC)
        if mode == "w":
            writer.writeheader()
        writer.writerows([asdict(item) for item in data])


def process_single_file(input_file: Path, movies_csv: Path, shows_csv: Path) -> None:
    """Processes a single JSON file."""
    data = load_json(input_file)
    movies, shows = filter_json(data)

    write_CSV(movies, movies_csv)
    write_CSV(shows, shows_csv)
    print(f"Processed {input_file.name}: {len(movies)} movies, {len(shows)} episodes.")


def process_watched_history(
    dir: Path,
    movies_csv: Path = Path("movies.csv"),
    shows_csv: Path = Path("shows.csv"),
) -> None:
    """Finds all history-*.json files in a directory and processes them."""
    history_files = list(dir.glob("history-*.json"))
    if not history_files:
        print(f"No files matching 'history-*.json' found in {dir}")
        return
    print(f"Found {len(history_files)} files to process...")
    for file_path in history_files:
        process_single_file(file_path, movies_csv, shows_csv)


def process_watchlist(file: Path, watchlist_csv: Path = Path("watchlist.csv")):
    """
    Writes CSV for watchlist
    """
    return


def flag_parser():
    parser = argparse.ArgumentParser(
        description="Convert trakt data download into csv for movies and shows"
    )

    parser.add_argument(
        "-i",
        "--input",
        required=True,
        type=Path,
        help="Path to directory containing data download",
    )
    parser.add_argument(
        "-x",
        "--extract",
        action="store_true",
        help="Recursively extract archives in input directory",
    )
    return parser.parse_args()


if __name__ == "__main__":
    args = flag_parser()
    data_dir: Path = args.input
    process_watched_history(
        dir=Path("surferhair/watched/history-1.json"),
        movies_csv=Path("movies.csv"),
        shows_csv=Path("shows.csv"),
    )
