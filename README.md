# 2026-12-08-make

Demo repository for DSCI 522 lecture 7: data analysis pipelines and GNU Make.

We ask whether a penguin's flipper length predicts its body mass,
using the Palmer penguins data.
Each step of the analysis is a script in `scripts/`
that reads the file the step before it wrote.
The report in `reports/` only shows the tables and figure the scripts saved.

## Layout

```
scripts/     one script per step of the analysis
data/        made by the scripts: raw/ and processed/
results/     made by the scripts: tables/, models/, figures/
reports/     report.qmd, one child document per section, references.bib
```

## Start the container

The environment is in a Docker container,
from the course's example [docker-uv-renv](https://github.com/chendaniely/docker-uv-renv) (Python only).
Make an ssh key if you don't have one (`ssh-keygen -t ed25519`), then:

```bash
docker compose build                    # build the image (once, takes a few minutes)
docker compose up --detach              # start the container
docker compose exec analysis-env bash   # open a terminal in it, in /workspace
```

Or connect over ssh (for example with Positron) to `root@localhost:2222`, and open `/workspace`.
`docker compose down` stops the container.

## Run the analysis

In the container, from `/workspace`, run the scripts in this order:

```bash
uv run python scripts/get_data.py \
    --output data/raw/penguins.csv

uv run python scripts/clean_data.py \
    --input data/raw/penguins.csv \
    --output data/processed/penguins_clean.csv

uv run python scripts/split_data.py \
    --input data/processed/penguins_clean.csv \
    --train data/processed/penguins_train.csv \
    --test data/processed/penguins_test.csv \
    --seed 522

uv run python scripts/species_counts.py \
    --input data/processed/penguins_train.csv \
    --output results/tables/species_counts.csv

uv run python scripts/fit_model.py \
    --train data/processed/penguins_train.csv \
    --model results/models/penguin_lm.pickle

uv run python scripts/evaluate_model.py \
    --test data/processed/penguins_test.csv \
    --model results/models/penguin_lm.pickle \
    --metrics results/tables/model_metrics.csv \
    --figure results/figures/fit.png

uv run quarto render reports/report.qmd
```

The report is `reports/report.html`.
Each script explains its options with `--help`, for example `uv run python scripts/split_data.py --help`.

Or run every step, then publish the report to `docs/index.html`, with one command:

```bash
bash runall.sh
```
