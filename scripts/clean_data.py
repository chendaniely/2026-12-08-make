"""Validate the raw penguins data, drop rows with missing values, and save it."""

from pathlib import Path

import click
import pandas as pd
import pointblank as pb


@click.command()
@click.option("--input", "input_path", required=True, help="Path to the raw CSV.")
@click.option("--output", required=True, help="Path to write the cleaned CSV.")
def main(input_path, output):
    """Stop if the raw data fails a check, otherwise save it without missing values."""
    penguins = pd.read_csv(input_path)

    # stop here, before writing anything, if a check fails
    (
        pb.Validate(data=penguins)
        .col_exists(columns=["species", "island", "flipper_length_mm", "body_mass_g"])
        .col_vals_in_set(columns="species", set=["Adelie", "Chinstrap", "Gentoo"])
        .col_vals_between(
            columns="flipper_length_mm", left=150, right=250, na_pass=True
        )
        .col_vals_between(columns="body_mass_g", left=2000, right=7000, na_pass=True)
        .interrogate()
        .assert_passing()
    )

    Path(output).parent.mkdir(parents=True, exist_ok=True)
    penguins.dropna().to_csv(output, index=False)


if __name__ == "__main__":
    main()
