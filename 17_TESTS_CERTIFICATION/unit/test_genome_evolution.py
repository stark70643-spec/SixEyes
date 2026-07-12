"""Architecture-stage deterministic evolution tests."""

from app.services.genome_evolution import (
    NumericParameterSpec,
    categorical_replace,
    mutate_numeric_uniform,
    uniform_crossover,
)


def test_numeric_mutation_is_deterministic() -> None:
    spec = NumericParameterSpec(minimum=1, maximum=20, step=1)
    first = mutate_numeric_uniform(
        genotype={"lookback": 10},
        parameter="lookback",
        spec=spec,
        maximum_change=5,
        seed=42,
    )
    second = mutate_numeric_uniform(
        genotype={"lookback": 10},
        parameter="lookback",
        spec=spec,
        maximum_change=5,
        seed=42,
    )
    assert first == second


def test_uniform_crossover_is_deterministic() -> None:
    parent_a = {"a": 1, "b": 2, "c": 3}
    parent_b = {"a": 10, "b": 20, "c": 30}
    assert uniform_crossover(
        parent_a=parent_a,
        parent_b=parent_b,
        seed=7,
    ) == uniform_crossover(
        parent_a=parent_a,
        parent_b=parent_b,
        seed=7,
    )


def test_categorical_replace_changes_when_possible() -> None:
    result = categorical_replace(
        genotype={"session": "NY"},
        parameter="session",
        allowed_values=["NY", "LONDON"],
        seed=1,
    )
    assert result["session"] == "LONDON"
