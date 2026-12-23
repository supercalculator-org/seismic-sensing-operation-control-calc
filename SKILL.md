---
name: 0-4-vs-63-m-s-four-unit-system-runs-three-hit-the-ceiling-a-57-5-spread
description: 'Data comparison report: 0.4 vs 0.63 m/s: Four Unit-System Runs, Three Hit the Ceiling, a 57.5% Spread. 2 dependency-free calculators with step-by-step formulas, units, thresholds and sample cases. Run python/node scripts under src/ locally; no network access required.'
triggers:
  - '0.4 vs 0.63 m/s: Four Unit-System Runs, Three Hit the Ceiling, a 57.5% Spread'
  - 'low speed operation'
  - 'seismic elevator control'
  - 'nearest floor landing'
  - 'unit system comparison'
  - 'speed cap truncation'
  - 'e11-elevator_safety-07-005--ph-9088'
  - 'e10-uav_airframe-04-023--ph-8413'
---

# 0.4 vs 0.63 m/s: Four Unit-System Runs, Three Hit the Ceiling, a 57.5% Spread

[![Domain](https://img.shields.io/badge/domain-Physics-%26-Mechanics-2563EB)](https://www.supercalculator.top) [![Sub-category](https://img.shields.io/badge/sub-PH-07-0F172A)](https://www.supercalculator.top) [![Zenodo](https://img.shields.io/badge/Zenodo-DOI_10%2E5281%2Fzenodo%2E25479952-blue)](https://doi.org/10.5281/zenodo.25479952) [![Kaggle](https://img.shields.io/badge/Kaggle-DOI_10%2E34740%2Fkaggle%2Fdsv%2F24674451-20BEFF)](https://doi.org/10.34740/kaggle/dsv/24674451) [![HuggingFace](https://img.shields.io/badge/HuggingFace-DOI_10%2E57967%2Fhf%2F12633-FFD21E)](https://doi.org/10.57967/hf/12633)

**DOI**: [Zenodo 10.5281/zenodo.25479952](https://doi.org/10.5281/zenodo.25479952) · [Kaggle 10.34740/kaggle/dsv/24674451](https://doi.org/10.34740/kaggle/dsv/24674451) · [HuggingFace 10.57967/hf/12633](https://doi.org/10.57967/hf/12633)

Scanning four reproducible parameter sets for seismic-sensing elevator low-speed operation returns a measured range of 0.4 to 0.63 m/s.

Domain: **Physics & Mechanics / 物理与力学** (`PH`), sub-category `PH-07` (Oscillations & Waves). Article `TRD-03859`, key `ph-07-unit-system-seismic-elevator-low-speed-4-cases`.

## What this skill provides

- 2 real calculators, each implemented as a pure function in `src/<slug>.js` (CommonJS `calculate(inputs, units)`) and `src/<slug>.py` (Python `calculate(inputs, units)`).
- Every call returns `{ outputs, steps, status, triggered_threshold_index }`; `steps` is a numbered, fully substituted formula chain suitable for audit trails.
- `data/sample_cases.json` holds 5 typical operating cases per calculator; `data/chart_data.json` (trend reports) holds the raw comparison series.
- Zero network calls, zero external dependencies, zero data retention.

## Tools, inputs and outputs

### `PH-9088` — Seismic Sensing & Operation Control · Nearest-Landing Low-Speed Running Speed Calculator

- Slug: `e11-elevator_safety-07-005--ph-9088` · Site: https://www.supercalculator.top/calc/e11-elevator_safety-07-005--ph-9088 · Standard: `EXT11-EN8173`
- Source: `src/e11-elevator_safety-07-005--ph-9088.js` / `src/e11-elevator_safety-07-005--ph-9088.py`
- Inputs:
  - `rated_speed` (number, default `1.6`, unit `m/s`, allowed: m/s / m/min / ft/min / km/h)
  - `seismic_accel` (number, default `1.5`, unit `m/s2`, allowed: m/s2 / g / gal / ft/s2)
  - `decel_rate` (number, default `0.6`, unit `m/s2`, allowed: m/s2 / g / ft/s2)
  - `speed_ratio` (number, default `0.25`, unit `empty`, allowed: empty)
  - `speed_cap` (number, default `0.63`, unit `m/s`, allowed: m/s / m/min / ft/min)
  - `floor_height` (number, default `3`, unit `m`, allowed: m / mm / ft / in)
  - `response_delay` (number, default `0.5`, unit `s`, allowed: s / ms / min)
  - `leveling_time` (number, default `1`, unit `s`, allowed: s / ms)
- Outputs:
  - `low_speed` (unit `m/s`, precision 3, PRIMARY)
  - `seismic_ratio` (unit `1`, precision 4)
  - `braking_distance` (unit `m`, precision 3)
  - `response_distance` (unit `m`, precision 3)
  - `total_stop_distance` (unit `m`, precision 3)
  - `stop_time` (unit `s`, precision 3)
  - `safety_margin` (unit `1`, precision 4)

### `PH-8413` — Structural Vibration & Modes · Flutter Speed · Frequency Error % Calculator

- Slug: `e10-uav_airframe-04-023--ph-8413` · Site: https://www.supercalculator.top/calc/e10-uav_airframe-04-023--ph-8413 · Standard: `EXT10-DO160G`
- Source: `src/e10-uav_airframe-04-023--ph-8413.js` / `src/e10-uav_airframe-04-023--ph-8413.py`
- Inputs:
  - `semi_chord` (number, default `0.35`, unit `m`, allowed: m / cm / mm / in)
  - `torsion_freq` (number, default `6`, unit `Hz`, allowed: Hz / kHz / rad/s)
  - `bending_freq` (number, default `4`, unit `Hz`, allowed: Hz / kHz / rad/s)
  - `mass_per_length` (number, default `8`, unit `kg/m`, allowed: kg/m / g/cm / lb/ft)
  - `air_density` (number, default `1.225`, unit `kg/m³`, allowed: kg/m³ / g/cm³ / slug/ft³)
  - `design_dive_speed` (number, default `30`, unit `m/s`, allowed: m/s / km/h / kt / ft/s)
  - `measured_torsion_freq` (number, default `5.85`, unit `Hz`, allowed: Hz / rad/s)
  - `required_margin` (number, default `1.2`, unit `-`, allowed: -)
- Outputs:
  - `flutter_speed` (unit `m/s`, precision 3, PRIMARY)
  - `flutter_dynamic_pressure` (unit `Pa`, precision 3)
  - `flutter_margin` (unit `-`, precision 3)
  - `frequency_error_pct` (unit `%`, precision 3)
  - `mass_ratio` (unit `-`, precision 3)
  - `frequency_ratio` (unit `-`, precision 3)

## When to use

- Answering quantitative questions in Physics & Mechanics / Oscillations & Waves, especially unit conversions and threshold interpretation.
- Reproducing any number in the linked Insights article from first principles.
- Building an auditable calculation chain; each `steps` entry carries `formula`, `substituted`, `value` and `unit`.
- Cross-checking against the hosted calculators at https://www.supercalculator.top/calc/<slug> or exporting a PDF report with an audit chain.

## Commands (local scripts)

```bash
# Run every calculator against its sample_cases (no install needed)
node src/run_all.js

# One calculator, Node
node -e 'const {calculate}=require("./src/e11-elevator_safety-07-005--ph-9088.js"); console.log(calculate({"rated_speed":1.6,"seismic_accel":0.5,"decel_rate":0.6,"speed_ratio":0.25,"speed_cap":0.63,"floor_height":3,"response_delay":0.5,"leveling_time":1}, {"rated_speed":"m/s","seismic_accel":"m/s2","decel_rate":"m/s2","speed_ratio":"empty","speed_cap":"m/s","floor_height":"m","response_delay":"s","leveling_time":"s"}));'

# One calculator, Python
python -c "import runpy; m=runpy.run_path('src/e11-elevator_safety-07-005--ph-9088.py'); print(m['calculate']({'rated_speed': 1.6, 'seismic_accel': 0.5, 'decel_rate': 0.6, 'speed_ratio': 0.25, 'speed_cap': 0.63, 'floor_height': 3, 'response_delay': 0.5, 'leveling_time': 1}, {'rated_speed': 'm/s', 'seismic_accel': 'm/s2', 'decel_rate': 'm/s2', 'speed_ratio': 'empty', 'speed_cap': 'm/s', 'floor_height': 'm', 'response_delay': 's', 'leveling_time': 's'}))"

# Open the offline interactive preview
# double-click preview.html (single file, no CDN)
```

## Citation & DOI

This repository is registered under three primary DOIs:

- Zenodo: [10.5281/zenodo.25479952](https://doi.org/10.5281/zenodo.25479952)
- Kaggle: [10.34740/kaggle/dsv/24674451](https://doi.org/10.34740/kaggle/dsv/24674451)
- HuggingFace: [10.57967/hf/12633](https://doi.org/10.57967/hf/12633)

## Reference

- Full report: https://www.supercalculator.top/insights/ph-07-unit-system-seismic-elevator-low-speed-4-cases
- MCP config example: `mcp-config.json` (stateless JSON-RPC, zero-retention)
- License: MIT © TRANSCEND DATA LLC
