"""Architecture-stage Genome identity tests."""

from app.services.genome_identity import (
    next_campaign_id,
    next_generation_id,
    valid_genome_id,
)


def test_genome_id_validation() -> None:
    assert valid_genome_id("#ABC")
    assert valid_genome_id("#A1B2")
    assert not valid_genome_id("#AB")
    assert not valid_genome_id("ABC")


def test_next_campaign_id() -> None:
    assert next_campaign_id([]) == "#CAMP-01"
    assert next_campaign_id(["#CAMP-01", "#CAMP-02"]) == "#CAMP-03"


def test_next_generation_id() -> None:
    assert next_generation_id([]) == "GEN-01"
    assert next_generation_id(["GEN-01", "GEN-09"]) == "GEN-10"
