from app.services.dependency_validation import Dependency, validate_dependencies


def test_hard_unavailable_blocks():
    r=validate_dependencies([Dependency('risk','HARD_REQUIRED',False,False)])
    assert not r.eligible
    assert 'HARD_UNAVAILABLE:risk' in r.hard_failures


def test_optional_unavailable_warns():
    r=validate_dependencies([Dependency('ai','OPTIONAL',False,False)])
    assert r.eligible
    assert 'OPTIONAL_UNAVAILABLE:ai' in r.warnings


def test_invalid_rights_blocks_required_route():
    r=validate_dependencies([Dependency('data','SOFT_REQUIRED',True,True,False)])
    assert not r.eligible
