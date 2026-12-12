import math
import pytest
from exercises.basics import age_from_year,circle_metrics,linear_transform

@pytest.mark.parametrize('year,reference,expected',[('1989',2019,30),(2000,2026,26),(2026,2026,0)])
def test_age(year,reference,expected):
    assert age_from_year(year,reference)==expected

@pytest.mark.parametrize('value',[-1,float('nan'),float('inf')])
def test_invalid_radius(value):
    with pytest.raises(ValueError): circle_metrics(value)

def test_circle():
    circumference,area=circle_metrics(20)
    assert math.isclose(circumference,40*math.pi)
    assert math.isclose(area,400*math.pi)
    assert circle_metrics(0)==(0,0)

def test_future_year():
    with pytest.raises(ValueError): age_from_year(2027,2026)

def test_linear():
    assert linear_transform(10)==35
