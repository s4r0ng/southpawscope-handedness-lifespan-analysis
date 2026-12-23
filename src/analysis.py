"""Handedness and age at death: can cohort effects alone create a lifespan gap?

The model assumes handedness has NO effect on when anyone dies. The only thing
that differs between generations is how many people report being left-handed.

    P(age | hand) = P(hand | age) * P(age) / P(hand)

Run from the repository root:  python src/analysis.py
"""
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
SURVEY_YEAR = 1986
SEXES = ("Both Sexes", "Male", "Female")


def load_rates():
    """Left-handed rate (%) by age in the survey, ages 10 to 86."""
    rates = pd.read_csv(ROOT / "data/handedness_rate_by_age_gilbert_wysocki_1992.csv")
    rates["Both Sexes"] = rates[["Male", "Female"]].mean(axis=1)
    return rates.sort_values("Age").reset_index(drop=True)


def load_deaths():
    """US deaths by single year of age, 1999."""
    d = pd.read_csv(ROOT / "data/us_death_distribution_by_age_sex_cdc_1999.csv", skiprows=[1])
    d["Age"] = pd.to_numeric(d["Age"], errors="coerce")
    return d.dropna(subset=["Age", "Both Sexes"]).fillna(0).reset_index(drop=True)


def p_lh_given_age(ages, study_year, sex, rates, window=10, strength=1.0):
    """P(left-handed | age at death in study_year).

    window   : survey ages averaged to extend rates beyond the observed range
    strength : 1 = observed cohort trend, 0 = same rate for every generation
    """
    r = rates[sex].to_numpy()
    first, last = int(rates["Age"].iloc[0]), int(rates["Age"].iloc[-1])
    age_in_survey = np.asarray(ages, dtype=float) - (study_year - SURVEY_YEAR)
    p = np.interp(age_in_survey, rates["Age"], r)
    p[age_in_survey < first] = r[:window].mean()   # born after the youngest surveyed
    p[age_in_survey > last] = r[-window:].mean()   # born before the oldest surveyed
    flat = r.mean()
    return (flat + strength * (p - flat)) / 100


def summarise(study_year, sex="Both Sexes", window=10, strength=1.0, rates=None, deaths=None):
    rates = load_rates() if rates is None else rates
    deaths = load_deaths() if deaths is None else deaths
    ages = deaths["Age"].to_numpy(float)
    prior = deaths[sex].to_numpy(float)
    prior = prior / prior.sum()
    like = p_lh_given_age(ages, study_year, sex, rates, window, strength)
    p_lh = (like * prior).sum()
    left = (ages * like * prior).sum() / p_lh
    right = (ages * (1 - like) * prior).sum() / (1 - p_lh)
    return {"study_year": study_year, "sex": sex, "p_lh_pct": 100 * p_lh,
            "mean_age_death_LH": left, "mean_age_death_RH": right, "gap_years": right - left}


def main():
    rates, deaths = load_rates(), load_deaths()
    out = ROOT / "results"
    out.mkdir(exist_ok=True)
    main_table = pd.DataFrame([summarise(y, s, rates=rates, deaths=deaths)
                               for y in (1990, 2018) for s in SEXES])
    main_table.round(2).to_csv(out / "gap_by_year_and_sex.csv", index=False)
    checks = pd.DataFrame([{"window": w, **{f"gap_{y}": summarise(y, window=w, rates=rates, deaths=deaths)["gap_years"]
                                            for y in (1990, 2018)}} for w in (5, 10, 15, 20)])
    checks.round(2).to_csv(out / "sensitivity_extension_window.csv", index=False)
    print(main_table.round(2).to_string(index=False))
    print()
    print(checks.round(2).to_string(index=False))
    flat = summarise(1990, strength=0, rates=rates, deaths=deaths)["gap_years"]
    print(f"\nGap with the same left-handed rate for every generation: {abs(flat):.2f} years")


if __name__ == "__main__":
    main()
