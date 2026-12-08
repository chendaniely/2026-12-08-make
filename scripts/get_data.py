"""Download the Palmer penguins data and save it as a CSV."""

from pathlib import Path

import click
from palmerpenguins import load_penguins

# here's a get data change


@click.command()
@click.option("--output", required=True, help="Path to write the raw CSV.")
def main(output):
    """Load the Palmer penguins data and save it, unchanged, as a CSV."""
    Path(output).parent.mkdir(parents=True, exist_ok=True)
    load_penguins().to_csv(output, index=False)


if __name__ == "__main__":
    main()
