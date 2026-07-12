from datetime import UTC, datetime, timedelta
from decimal import Decimal
import pytest
from pydantic import ValidationError

from app.schemas.integration_closure_contracts import (
    CanonicalEventEnvelope, DomainReadinessResult, PageContract,
    SystemReadinessReport,
)


def test_event_recorded_time_cannot_precede_occurrence():
    now=datetime.now(UTC)
    with pytest.raises(ValidationError):
        CanonicalEventEnvelope(event_id='E1',event_type='X',event_version=1,aggregate_type='A',aggregate_id='1',sequence_number=0,occurred_at=now,recorded_at=now-timedelta(seconds=1),producer='p',schema_version='v1',correlation_id='c',idempotency_key='i',environment='TEST',payload_checksum='x',classification='INTERNAL',retention_class='STANDARD')


def test_page_route_requires_slash():
    with pytest.raises(ValidationError):
        PageContract(page_id='P',title='P',route='bad',required_permissions=[],required_capabilities=[],primary_data_contracts=[],realtime_topics=[],states={},actions=[],accessibility_requirements=[],audit_events=[])


def test_hard_failure_cannot_be_ready():
    now=datetime.now(UTC)
    with pytest.raises(ValidationError):
        SystemReadinessReport(readiness_report_id='R',environment='PROD',release_id='1',domain_results=[DomainReadinessResult(domain='Risk',required=True,state='FAILED',score=Decimal('0'),hard_failures=['DOWN'])],hard_failures=[],warnings=[],readiness_state='READY',generated_at=now,expires_at=now+timedelta(minutes=1))
