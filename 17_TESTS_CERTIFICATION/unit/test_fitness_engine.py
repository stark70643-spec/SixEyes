"""Architecture-stage fitness-engine tests."""

from app.services.fitness_engine import MetricInput, weighted_fitness


def test_hard_gate_failure_blocks_composite() -> None:
    result = weighted_fitness([
        MetricInput(
            name="drawdown",
            normalized_value=0.8,
            weight=1.0,
            hard_gate_passed=False,
        )
    ])
    assert result.hard_gates_passed is False
    assert result.composite_score is None


def test_missing_metric_does_not_become_favorable() -> None:
    result = weighted_fitness([
        MetricInput(
            name="return",
            normalized_value=None,
            weight=1.0,
            hard_gate_passed=True,
        )
    ])
    assert result.composite_score is None
    assert result.warnings


def test_weighted_score() -> None:
    result = weighted_fitness([
        MetricInput(
            name="return",
            normalized_value=0.8,
            weight=2.0,
            hard_gate_passed=True,
        ),
        MetricInput(
            name="drawdown",
            normalized_value=0.6,
            weight=1.0,
            hard_gate_passed=True,
        ),
    ])
    assert result.composite_score is not None
    assert abs(result.composite_score - (2.2 / 3.0)) < 1e-12
