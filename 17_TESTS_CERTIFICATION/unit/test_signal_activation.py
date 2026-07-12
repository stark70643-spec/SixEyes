"""Architecture-stage Signal activation tests."""

from app.services.signal_activation import GateInput, evaluate_activation


def test_hard_block_blocks_activation() -> None:
    result = evaluate_activation([
        GateInput(
            gate_id="ACCOUNT",
            state="BLOCK",
            hard=True,
            reason_codes=("ACCOUNT_BLOCK",),
        )
    ])
    assert result.final_decision == "BLOCK"


def test_advisory_warning_activates_with_caution() -> None:
    result = evaluate_activation([
        GateInput(gate_id="QA", state="PASS", hard=True),
        GateInput(
            gate_id="OPTIONS",
            state="PASS_WITH_CAUTION",
            hard=False,
            warnings=("OPTIONS_PARTIAL",),
        ),
    ])
    assert result.final_decision == "ACTIVATE_WITH_CAUTION"


def test_all_pass_activates() -> None:
    result = evaluate_activation([
        GateInput(gate_id="QA", state="PASS", hard=True),
        GateInput(gate_id="ACCOUNT", state="PASS", hard=True),
        GateInput(gate_id="RISK", state="PASS", hard=True),
    ])
    assert result.final_decision == "ACTIVATE"
