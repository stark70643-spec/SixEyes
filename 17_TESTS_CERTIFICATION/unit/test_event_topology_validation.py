from datetime import UTC, datetime, timedelta
from app.services.event_topology_validation import Envelope, sequence_transition_valid, validate_envelope


def test_valid_envelope():
    now=datetime.now(UTC)
    e=Envelope('E','A',0,now,now,'I','C')
    assert validate_envelope(e)==()


def test_invalid_time_detected():
    now=datetime.now(UTC)
    e=Envelope('E','A',0,now,now-timedelta(seconds=1),'I','C')
    assert 'RECORDED_BEFORE_OCCURRED' in validate_envelope(e)


def test_sequence_transition():
    assert sequence_transition_valid(None,0)
    assert sequence_transition_valid(4,5)
    assert not sequence_transition_valid(4,6)
