# runall.sh
# DSCI 522, lecture 7, 2026-12-08
#
# Runs the whole penguins analysis, top to bottom,
# from downloading the data to publishing the report.
# Takes no arguments.
#
# Usage: bash runall.sh

# download the data
uv run python scripts/get_data.py \
    --output data/raw/penguins.csv

# validate and clean it
uv run python scripts/clean_data.py \
    --input data/raw/penguins.csv \
    --output data/processed/penguins_clean.csv

# split it into training and test data
uv run python scripts/split_data.py \
    --input data/processed/penguins_clean.csv \
    --train data/processed/penguins_train.csv \
    --test data/processed/penguins_test.csv \
    --seed 522

# table of species in the training data
uv run python scripts/species_counts.py \
    --input data/processed/penguins_train.csv \
    --output results/tables/species_counts.csv

# fit the model
uv run python scripts/fit_model.py \
    --train data/processed/penguins_train.csv \
    --model results/models/penguin_lm.pickle

# score it on the test data, and plot it
uv run python scripts/evaluate_model.py \
    --test data/processed/penguins_test.csv \
    --model results/models/penguin_lm.pickle \
    --metrics results/tables/model_metrics.csv \
    --figure results/figures/fit.png

# write the report
uv run quarto render reports/report.qmd

# publish it on GitHub Pages
mkdir -p docs
cp reports/report.html docs/index.html
touch docs/.nojekyll
