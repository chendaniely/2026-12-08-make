# Makefile
# DSCI 522, lecture 7, 2026-12-08
#
# Runs the penguins analysis, rerunning only the steps whose inputs changed.
#
# Usage:
#   make all      run everything, ending with the published report
#   make clean    delete everything the analysis made

.PHONY: all clean publish

# run the whole analysis
all: publish

# download the data
data/raw/penguins.csv: scripts/get_data.py
	uv run python scripts/get_data.py \
		--output data/raw/penguins.csv

# validate and clean it
data/processed/penguins_clean.csv: data/raw/penguins.csv scripts/clean_data.py
	uv run python scripts/clean_data.py \
		--input data/raw/penguins.csv \
		--output data/processed/penguins_clean.csv

# split it into training and test data: one script, two targets
data/processed/penguins_train.csv data/processed/penguins_test.csv: data/processed/penguins_clean.csv scripts/split_data.py
	uv run python scripts/split_data.py \
		--input data/processed/penguins_clean.csv \
		--train data/processed/penguins_train.csv \
		--test data/processed/penguins_test.csv \
		--seed 522

# table of species in the training data
results/tables/species_counts.csv: data/processed/penguins_train.csv scripts/species_counts.py
	uv run python scripts/species_counts.py \
		--input data/processed/penguins_train.csv \
		--output results/tables/species_counts.csv

# fit the model
results/models/penguin_lm.pickle: data/processed/penguins_train.csv scripts/fit_model.py
	uv run python scripts/fit_model.py \
		--train data/processed/penguins_train.csv \
		--model results/models/penguin_lm.pickle

# score it on the test data, and plot it: one script, two targets
results/tables/model_metrics.csv results/figures/fit.png: data/processed/penguins_test.csv results/models/penguin_lm.pickle scripts/evaluate_model.py
	uv run python scripts/evaluate_model.py \
		--test data/processed/penguins_test.csv \
		--model results/models/penguin_lm.pickle \
		--metrics results/tables/model_metrics.csv \
		--figure results/figures/fit.png

# write the report from the saved tables and figure
reports/report.html: reports/report.qmd reports/references.bib \
		reports/_intro.qmd reports/_data.qmd reports/_methods.qmd \
		reports/_results.qmd reports/_discussion.qmd \
		results/tables/species_counts.csv \
		results/tables/model_metrics.csv \
		results/figures/fit.png
	uv run quarto render reports/report.qmd

# publish the report on GitHub Pages
publish: docs/index.html

docs/index.html: reports/report.html
	mkdir -p docs
	cp reports/report.html docs/index.html
	touch docs/.nojekyll

# delete everything the analysis made
clean:
	rm -rf data/raw data/processed
	rm -rf results
	rm -f reports/report.html
	rm -rf docs
