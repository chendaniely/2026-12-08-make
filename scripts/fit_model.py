"""Fit a linear regression of body mass on flipper length to the training data."""

import pickle
from pathlib import Path

import click
import pandas as pd
from sklearn.linear_model import LinearRegression


@click.command()
@click.option("--train", required=True, help="Path to the training CSV.")
@click.option("--model", required=True, help="Path to write the fitted model (pickle).")
def main(train, model):
    """Fit the model and save it with pickle."""
    penguins = pd.read_csv(train)
    lm = LinearRegression().fit(
        penguins[["flipper_length_mm"]], penguins["body_mass_g"]
    )

    Path(model).parent.mkdir(parents=True, exist_ok=True)
    with open(model, "wb") as f:
        pickle.dump(lm, f)


if __name__ == "__main__":
    main()
