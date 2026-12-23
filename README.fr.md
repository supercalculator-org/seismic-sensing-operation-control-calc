[English](README.md) | [简体中文](README.zh-CN.md) | [繁體中文](README.zh-TW.md) | [日本語](README.ja.md) | **Français** | [Español](README.es.md)

# 0,4 contre 0,63 m/s : quatre jeux d'unités, trois plafonnés, un écart de 57,5 %

[![Domain](https://img.shields.io/badge/domain-Physics-%26-Mechanics-2563EB)](https://www.supercalculator.top) [![Sub-category](https://img.shields.io/badge/sub-PH-07-0F172A)](https://www.supercalculator.top) [![Zenodo](https://img.shields.io/badge/Zenodo-DOI_10%2E5281%2Fzenodo%2E25479952-blue)](https://doi.org/10.5281/zenodo.25479952) [![Kaggle](https://img.shields.io/badge/Kaggle-DOI_10%2E34740%2Fkaggle%2Fdsv%2F24674451-20BEFF)](https://doi.org/10.34740/kaggle/dsv/24674451) [![HuggingFace](https://img.shields.io/badge/HuggingFace-DOI_10%2E57967%2Fhf%2F12633-FFD21E)](https://doi.org/10.57967/hf/12633)

**DOI**: [Zenodo 10.5281/zenodo.25479952](https://doi.org/10.5281/zenodo.25479952) · [Kaggle 10.34740/kaggle/dsv/24674451](https://doi.org/10.34740/kaggle/dsv/24674451) · [HuggingFace 10.57967/hf/12633](https://doi.org/10.57967/hf/12633)

> Citez ou téléchargez ce dépôt via les trois DOI enregistrés ci-dessus.

**Quatre jeux de paramètres reproductibles pour la détection sismique et l'arrêt à l'étage le plus proche donnent une plage mesurée de 0,4 à 0,63 m/s.**

| Champ | Valeur |
| --- | --- |
| Type de contenu | `data_trend_report` (trend) |
| Domaine | Physics & Mechanics / 物理与力学 (`PH`) |
| Sous-catégorie | Oscillations & Waves / 振动与波 (`PH-07`) |
| Calculateurs associés | 2 |
| ID de l’article | `TRD-03859` |
| Licence | MIT © TRANSCEND DATA LLC |

## Points clés

> L'écart ne vient pas d'une conversion d'unités mais d'un plafonnement dur à 0,63 m/s : la référence reste à 0,40 m/s, les trois autres sont ramenées à 0,63 m/s, soit +57,5 %.

### Questions traitées dans le rapport complet

- **Pourquoi trois cas renvoient-ils le même 0,63 m/s ? Le calcul a-t-il échoué ?**
- **L'écart entre 0,4 et 0,63 m/s vient-il d'une conversion d'unités ?**
- **À partir de quelle vitesse nominale le plafond s'active-t-il ?**
- **Peut-on utiliser 8,15 m/s² comme accélération de dimensionnement ?**

## Matrice des formules et paramètres

### Entrées

| Calculateur | Clé d’entrée | Type | Valeur par défaut | Unité | Unités autorisées |
| --- | --- | --- | ---: | --- | --- |
| `e11-elevator_safety-07-005--ph-9088` | `rated_speed` | number | 1.6 | m/s | m/s, m/min, ft/min, km/h |
| `e11-elevator_safety-07-005--ph-9088` | `seismic_accel` | number | 1.5 | m/s2 | m/s2, g, gal, ft/s2 |
| `e11-elevator_safety-07-005--ph-9088` | `decel_rate` | number | 0.6 | m/s2 | m/s2, g, ft/s2 |
| `e11-elevator_safety-07-005--ph-9088` | `speed_ratio` | number | 0.25 | empty | empty |
| `e11-elevator_safety-07-005--ph-9088` | `speed_cap` | number | 0.63 | m/s | m/s, m/min, ft/min |
| `e11-elevator_safety-07-005--ph-9088` | `floor_height` | number | 3 | m | m, mm, ft, in |
| `e11-elevator_safety-07-005--ph-9088` | `response_delay` | number | 0.5 | s | s, ms, min |
| `e11-elevator_safety-07-005--ph-9088` | `leveling_time` | number | 1 | s | s, ms |
| `e10-uav_airframe-04-023--ph-8413` | `semi_chord` | number | 0.35 | m | m, cm, mm, in |
| `e10-uav_airframe-04-023--ph-8413` | `torsion_freq` | number | 6 | Hz | Hz, kHz, rad/s |
| `e10-uav_airframe-04-023--ph-8413` | `bending_freq` | number | 4 | Hz | Hz, kHz, rad/s |
| `e10-uav_airframe-04-023--ph-8413` | `mass_per_length` | number | 8 | kg/m | kg/m, g/cm, lb/ft |
| `e10-uav_airframe-04-023--ph-8413` | `air_density` | number | 1.225 | kg/m³ | kg/m³, g/cm³, slug/ft³ |
| `e10-uav_airframe-04-023--ph-8413` | `design_dive_speed` | number | 30 | m/s | m/s, km/h, kt, ft/s |
| `e10-uav_airframe-04-023--ph-8413` | `measured_torsion_freq` | number | 5.85 | Hz | Hz, rad/s |
| `e10-uav_airframe-04-023--ph-8413` | `required_margin` | number | 1.2 | - | - |

### Sorties

| Calculateur | Clé de sortie | Unité | Précision | Sortie principale |
| --- | --- | --- | ---: | :---: |
| `e11-elevator_safety-07-005--ph-9088` | `low_speed` | m/s | 3 | ✓ |
| `e11-elevator_safety-07-005--ph-9088` | `seismic_ratio` | 1 | 4 |  |
| `e11-elevator_safety-07-005--ph-9088` | `braking_distance` | m | 3 |  |
| `e11-elevator_safety-07-005--ph-9088` | `response_distance` | m | 3 |  |
| `e11-elevator_safety-07-005--ph-9088` | `total_stop_distance` | m | 3 |  |
| `e11-elevator_safety-07-005--ph-9088` | `stop_time` | s | 3 |  |
| `e11-elevator_safety-07-005--ph-9088` | `safety_margin` | 1 | 4 |  |
| `e10-uav_airframe-04-023--ph-8413` | `flutter_speed` | m/s | 3 | ✓ |
| `e10-uav_airframe-04-023--ph-8413` | `flutter_dynamic_pressure` | Pa | 3 |  |
| `e10-uav_airframe-04-023--ph-8413` | `flutter_margin` | - | 3 |  |
| `e10-uav_airframe-04-023--ph-8413` | `frequency_error_pct` | % | 3 |  |
| `e10-uav_airframe-04-023--ph-8413` | `mass_ratio` | - | 3 |  |
| `e10-uav_airframe-04-023--ph-8413` | `frequency_ratio` | - | 3 |  |

### Formules principales (extraites des étapes src/)

| Calculateur | Formule |
| --- | --- |
| `e11-elevator_safety-07-005--ph-9088` | — |
| `e10-uav_airframe-04-023--ph-8413` | — |

## Calculateurs associés

Chaque calculateur ci-dessous est une implémentation réelle sans dépendance externe dans `src/`.

- **[Détection sismique et contrôle de fonctionnement · Calculateur de vitesse lente d'arrêt au plus proche niveau](https://www.supercalculator.top/fr/calc/e11-elevator_safety-07-005--ph-9088)** — `PH-9088` / `e11-elevator_safety-07-005--ph-9088`
  - Entrées: rated_speed (m/s), seismic_accel (m/s2), decel_rate (m/s2), speed_ratio (empty), speed_cap (m/s), floor_height (m), response_delay (s), leveling_time (s)
  - Sorties: low_speed (m/s), seismic_ratio (1), braking_distance (m), response_distance (m), total_stop_distance (m), stop_time (s), safety_margin (1)
  - Référence normative: `EXT11-EN8173` · Source: `src/e11-elevator_safety-07-005--ph-9088.js`, `src/e11-elevator_safety-07-005--ph-9088.py`
- **[Vibrations structurelles et modes · Vitesse de flottement · Erreur de fréquence %](https://www.supercalculator.top/fr/calc/e10-uav_airframe-04-023--ph-8413)** — `PH-8413` / `e10-uav_airframe-04-023--ph-8413`
  - Entrées: semi_chord (m), torsion_freq (Hz), bending_freq (Hz), mass_per_length (kg/m), air_density (kg/m³), design_dive_speed (m/s), measured_torsion_freq (Hz), required_margin (-)
  - Sorties: flutter_speed (m/s), flutter_dynamic_pressure (Pa), flutter_margin (-), frequency_error_pct (%), mass_ratio (-), frequency_ratio (-)
  - Référence normative: `EXT10-DO160G` · Source: `src/e10-uav_airframe-04-023--ph-8413.js`, `src/e10-uav_airframe-04-023--ph-8413.py`

## Structure du dépôt

```text
0-4-vs-63-m-s-four-unit-system-runs-three-hit-the-ceiling-a-57-5-spread/
├── README.md · README.zh-CN.md · README.zh-TW.md
├── README.ja.md · README.fr.md · README.es.md
├── insights.md
├── SKILL.md
├── mcp-config.json
├── preview.html
├── package.json
├── LICENSE
├── src/   (one .js + .py per calculator, plus run_all.js)
├── data/  (sample_cases.json, chart_data.json)
└── assets/ (optional cover.webp)
```

## Rapport complet

- Rapport complet (rapport de comparaison de données): [https://www.supercalculator.top/fr/insights/ph-07-unit-system-seismic-elevator-low-speed-4-cases](https://www.supercalculator.top/fr/insights/ph-07-unit-system-seismic-elevator-low-speed-4-cases)

## Démarrage rapide

```bash
# Exécuter tous les calculateurs avec leurs sample_cases
node src/run_all.js

# Un calculateur (Node, CommonJS)
node -e 'const {calculate}=require("./src/e11-elevator_safety-07-005--ph-9088.js"); console.log(calculate({"rated_speed":1.6,"seismic_accel":0.5,"decel_rate":0.6,"speed_ratio":0.25,"speed_cap":0.63,"floor_height":3,"response_delay":0.5,"leveling_time":1}, {"rated_speed":"m/s","seismic_accel":"m/s2","decel_rate":"m/s2","speed_ratio":"empty","speed_cap":"m/s","floor_height":"m","response_delay":"s","leveling_time":"s"}));'

# Un calculateur (Python)
python -c "import runpy; m=runpy.run_path('src/e11-elevator_safety-07-005--ph-9088.py'); print(m['calculate']({'rated_speed': 1.6, 'seismic_accel': 0.5, 'decel_rate': 0.6, 'speed_ratio': 0.25, 'speed_cap': 0.63, 'floor_height': 3, 'response_delay': 0.5, 'leveling_time': 1}, {'rated_speed': 'm/s', 'seismic_accel': 'm/s2', 'decel_rate': 'm/s2', 'speed_ratio': 'empty', 'speed_cap': 'm/s', 'floor_height': 'm', 'response_delay': 's', 'leveling_time': 's'}))"
```

## Citation et DOI

**DOI**: [Zenodo 10.5281/zenodo.25479952](https://doi.org/10.5281/zenodo.25479952) · [Kaggle 10.34740/kaggle/dsv/24674451](https://doi.org/10.34740/kaggle/dsv/24674451) · [HuggingFace 10.57967/hf/12633](https://doi.org/10.57967/hf/12633)

## Licence

MIT © TRANSCEND DATA LLC. Voir LICENSE.
