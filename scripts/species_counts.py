"""Count the penguins of each species in the training data."""

from pathlib import Path

import click
import pandas as pd


@click.command()
@click.option("--input", "input_path", required=True, help="Path to the training CSV.")
@click.option("--output", required=True, help="Path to write the table (CSV).")
def main(input_path, output):
    """Save a table with one row per species and its number of penguins."""
    penguins = pd.read_csv(input_path)
    counts = penguins["species"].value_counts().rename_axis("species")

    Path(output).parent.mkdir(parents=True, exist_ok=True)
    counts.reset_index(name="count").to_csv(output, index=False)


if __name__ == "__main__":
    main()
