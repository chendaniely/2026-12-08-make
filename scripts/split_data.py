"""Split the cleaned penguins data into a training set and a test set."""

from pathlib import Path

import click
import pandas as pd
from sklearn.model_selection import train_test_split


@click.command()
@click.option("--input", "input_path", required=True, help="Path to the cleaned CSV.")
@click.option("--train", required=True, help="Path to write the training CSV.")
@click.option("--test", required=True, help="Path to write the test CSV.")
@click.option(
    "--test-size", default=0.25, show_default=True, help="Share of rows in the test set."
)
@click.option("--seed", default=522, show_default=True, help="Random seed for the split.")
def main(input_path, train, test, test_size, seed):
    """Split the data at random, the same way every time for the same seed."""
    penguins = pd.read_csv(input_path)
    penguins_train, penguins_test = train_test_split(
        penguins, test_size=test_size, random_state=seed
    )

    Path(train).parent.mkdir(parents=True, exist_ok=True)
    Path(test).parent.mkdir(parents=True, exist_ok=True)
    penguins_train.to_csv(train, index=False)
    penguins_test.to_csv(test, index=False)


if __name__ == "__main__":
    main()
