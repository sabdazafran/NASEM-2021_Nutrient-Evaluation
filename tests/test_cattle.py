import pytest
from pydantic import ValidationError

from src.nasem_2021_nutrient_evaluation.models.cattle import DairyCow


def test_create_valid_cow():
    cow = DairyCow(
        ear_tag="4749",
        body_weight=450,
        body_condition_score=3.0,
        parity=2,
        days_in_milk=120,
        milk_yield=24.5,
    )

    assert cow.ear_tag == "4749"
    assert cow.body_weight == 450
    assert cow.milk_yield == 24.5


def test_invalid_body_weight():
    with pytest.raises(ValidationError):
        DairyCow(ear_tag="4749", body_weight=-100, body_condition_score=3.0, parity=2)


def test_invalid_bcs():
    with pytest.raises(ValidationError):
        DairyCow(ear_tag="4749", body_weight=450, body_condition_score=6.0, parity=2)
