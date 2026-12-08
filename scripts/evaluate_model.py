"""Score the fitted model on the test data, and plot its fit."""

import pickle
from pathlib import Path

import click
import matplotlib

matplotlib.use("Agg")  # save to a file, no window (works in the container)
import matplotlib.pyplot as plt
import pandas as pd
from sklearn.metrics import r2_score, root_mean_squared_error


@click.command()
@click.option("--test", required=True, help="Path to the test CSV.")
@click.option("--model", required=True, help="Path to the fitted model (pickle).")
@click.option("--metrics", required=True, help="Path to write the metrics table (CSV).")
@click.option("--figure", required=True, help="Path to write the figure (PNG).")
def main(test, model, metrics, figure):
    """Save the test-set R² and RMSE, and a plot of the test data with the fitted line."""
    penguins = pd.read_csv(test)
    with open(model, "rb") as f:
        lm = pickle.load(f)

    X = penguins[["flipper_length_mm"]]
    y = penguins["body_mass_g"]
    predicted = lm.predict(X)

    Path(metrics).parent.mkdir(parents=True, exist_ok=True)
    pd.DataFrame(
        {
            "n_test": [len(penguins)],
            "r2": [r2_score(y, predicted)],
            "rmse": [root_mean_squared_error(y, predicted)],
        }
    ).to_csv(metrics, index=False)

    Path(figure).parent.mkdir(parents=True, exist_ok=True)
    order = X["flipper_length_mm"].argsort()
    plt.scatter(X["flipper_length_mm"], y, alpha=0.5)
    plt.plot(X["flipper_length_mm"].iloc[order], predicted[order], color="black")
    plt.xlabel("Flipper length (mm)")
    plt.ylabel("Body mass (g)")
    plt.savefig(figure, dpi=150)


if __name__ == "__main__":
    main()
