import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from analysis import SEXES, load_deaths, summarise


def test_death_counts_match_published_total():
    assert load_deaths()["Both Sexes"].sum() == pytest.approx(2391399, rel=0.001)


@pytest.mark.parametrize("year,gap", [(1990, 5.54), (2018, 2.34)])
def test_headline_gaps(year, gap):
    assert summarise(year)["gap_years"] == pytest.approx(gap, abs=0.01)


@pytest.mark.parametrize("sex", SEXES)
def test_no_cohort_trend_means_no_gap(sex):
    assert summarise(1990, sex, strength=0)["gap_years"] == pytest.approx(0, abs=1e-9)
