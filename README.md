# NASEM 2021 Nutrient Evaluation

A Python project exploring dairy cattle data validation and the NASEM dairy
nutrient requirement model. It currently includes a validated dairy cow data
model, a small example, basic validation tests, and a script that runs the
`nasem-dairy` package's lactating cow demo and prints selected results.

## Requirements

- Python 3.12 or newer
- [uv](https://docs.astral.sh/uv/) for environment and dependency management

## Setup

Install the project and its development dependencies:

```bash
uv sync
```

## Examples

Print a sample cow summary:

```bash
uv run python app/main.py
```

Explore selected outputs from the NASEM demo:

```bash
uv run python tests/inspect_nasem.py
```

The demo script uses the example inputs provided by `nasem-dairy`; it does not
yet translate a `DairyCow` instance or a user-entered diet into NASEM inputs.

## Tests

Run the cow model validation tests with:

```bash
uv run pytest
```

## Current scope

`DairyCow` stores cow identification, breed, body condition and weight,
lactation, reproduction, and management information. Pydantic validates
several fields, including positive body weight and a body condition score
between 1 and 5. Connecting this model to user-provided diets and presenting
complete nutrient evaluation results are future work.
