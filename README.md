# SouthpawScope: Do Left-Handers Really Die Younger?

A Bayesian re-test of a famous statistic. In 1991, Halpern and Coren reported that left-handers died about nine years younger than right-handers.

**Finding:** a model that gives handedness *no effect at all* on death still produces a **5.5-year gap** (deaths in 1990). Give every generation the same left-handed rate and the gap drops to **zero**.

![Dashboard preview](assets/dashboard.png)

**[Open the live dashboard](https://s4r0ng.github.io/southpawscope-handedness-lifespan-analysis/)**, or download the repository and open `index.html`.

## Why the gap appears

People born in the early 1900s rarely reported being left-handed, partly because children were pushed to use their right hand. So the people who died old are mostly counted as right-handed, and left-handers look younger at death.

## Results

| Year of death | Population | Left-handed | Right-handed | Gap (years) |
|---|---|---|---|---|
| 1990 | All | 67.3 | 72.8 | 5.5 |
| 1990 | Male | 63.2 | 69.1 | 5.9 |
| 1990 | Female | 71.8 | 76.3 | 4.5 |
| 2018 | All | 70.3 | 72.6 | 2.3 |
| 2018 | Male | 67.1 | 68.8 | 1.7 |
| 2018 | Female | 73.6 | 76.3 | 2.7 |

Figures are mean age at death. The smaller 2018 gap is **not** a leftover biological effect: the model has none. It is the same generational difference, fading.

**Business takeaway:** these data give an insurer no basis for pricing on handedness.

## Method

`P(age | hand) = P(hand | age) × P(age) / P(hand)`

- `P(hand | age)`: survey rate for the person's birth year (1986 − age at survey)
- `P(age)`: distribution of US deaths in 1999
- Ages outside the survey range use the average of the nearest 10 ages. Using 5 to 20 ages moves the 1990 gap only between 5.3 and 5.5 years.

## Run it

```bash
pip install -r requirements.txt
python src/analysis.py          # writes results/
python src/build_dashboard.py   # writes index.html
pytest                          # checks the headline numbers
```

## Structure

| Path | Contents |
|---|---|
| `index.html` | Interactive dashboard |
| `src/` | Analysis, dashboard builder and template |
| `notebooks/` | Step-by-step walkthrough |
| `data/` | The two source datasets |
| `results/` | Generated tables |
| `tests/` | Checks on totals, headline gaps and the zero-gap case |
| `report/` | Written report |

## Limitations

- Shows that cohort differences are *enough* to produce the gap, not that handedness has zero effect on health.
- Handedness rates are self-reported and digitised from a published figure.
- 1999 death ages are reused for other years, so those are what-if scenarios.
- No confidence intervals yet.

## Sources

- [Gilbert & Wysocki (1992)](https://pubmed.ncbi.nlm.nih.gov/1528408/)
- [CDC, US deaths by age, 1999](https://www.cdc.gov/nchs/data/statab/vs00199_table310.pdf)
- [Ferres et al. (2023), a study reaching the same conclusion about cohort change](https://pmc.ncbi.nlm.nih.gov/articles/PMC10369838)

**Tools:** Python, pandas, NumPy, Matplotlib, HTML/CSS/JavaScript

**Author:** Sarang Mahajan
