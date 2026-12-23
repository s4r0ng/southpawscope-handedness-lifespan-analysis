"""Embed the CSV data into the dashboard template and write index.html."""
import json

from analysis import ROOT, SEXES, load_deaths, load_rates

rates, deaths = load_rates(), load_deaths()
data = {
    "rateAges": rates["Age"].astype(int).tolist(),
    "rates": {s: [round(float(v), 8) for v in rates[s]] for s in SEXES},
    "deathAges": deaths["Age"].astype(int).tolist(),
    "deaths": {s: deaths[s].astype(int).tolist() for s in SEXES},
}
html = (ROOT / "src/dashboard_template.html").read_text(encoding="utf-8")
(ROOT / "index.html").write_text(html.replace("__DATA__", json.dumps(data, separators=(",", ":"))), encoding="utf-8")
print("wrote index.html")
