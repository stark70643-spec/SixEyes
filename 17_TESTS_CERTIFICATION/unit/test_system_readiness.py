from decimal import Decimal
from app.services.system_readiness import DomainResult, assess_readiness


def test_all_ready():
    r=assess_readiness([DomainResult('Risk',True,'READY',Decimal('90')),DomainResult('Signal',True,'READY',Decimal('95'))])
    assert r.state=='READY'
    assert r.score==Decimal('90')


def test_required_failure_blocks():
    r=assess_readiness([DomainResult('Risk',True,'FAILED',Decimal('0'),('DOWN',))])
    assert r.state=='BLOCKED'


def test_optional_degraded_warns():
    r=assess_readiness([DomainResult('Risk',True,'READY',Decimal('90')),DomainResult('AI',False,'DEGRADED',Decimal('50'))])
    assert r.state=='READY_WITH_WARNINGS'
