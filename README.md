# Hello

Use python 3.13 or older for this project

Execute for quickstart: `./quickstart.sh`


# Rules

1. Merging into `main` is only for repo owners
2. Commit and push your initiatives only on your individual branches


# Launch

`python main.py`

## Flags

- `--no-render` to run app headless
- `--dump-best` to dump NN data with best result
- `--import` to run app with NN preset (enter filename from `preset/`)
- `--output-data` to print NN data of best fish in every generation

## Example

- `python main.py --no-render --dump-best`
- `python main.py --import` ... Enter preset file name: `random-brain-dump.jsonc`
