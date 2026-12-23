[English](README.md) | [简体中文](README.zh-CN.md) | [繁體中文](README.zh-TW.md) | **日本語** | [Français](README.fr.md) | [Español](README.es.md)

# 0.4 と 0.63 m/s：単位口径 4 組の実測で 3 組が上限に張り付き、差は 57.5%

[![Domain](https://img.shields.io/badge/domain-Physics-%26-Mechanics-2563EB)](https://www.supercalculator.top) [![Sub-category](https://img.shields.io/badge/sub-PH-07-0F172A)](https://www.supercalculator.top) [![Zenodo](https://img.shields.io/badge/Zenodo-DOI_10%2E5281%2Fzenodo%2E25479952-blue)](https://doi.org/10.5281/zenodo.25479952) [![Kaggle](https://img.shields.io/badge/Kaggle-DOI_10%2E34740%2Fkaggle%2Fdsv%2F24674451-20BEFF)](https://doi.org/10.34740/kaggle/dsv/24674451) [![HuggingFace](https://img.shields.io/badge/HuggingFace-DOI_10%2E57967%2Fhf%2F12633-FFD21E)](https://doi.org/10.57967/hf/12633)

**DOI**: [Zenodo 10.5281/zenodo.25479952](https://doi.org/10.5281/zenodo.25479952) · [Kaggle 10.34740/kaggle/dsv/24674451](https://doi.org/10.34740/kaggle/dsv/24674451) · [HuggingFace 10.57967/hf/12633](https://doi.org/10.57967/hf/12633)

> 上記の 3 つの登録済み DOI から本リポジトリの引用・ダウンロードができます。

**地震感知・運行規制・最寄階停止・低速運転速度を軸に、再現可能な 4 組のパラメータを走査。実測レンジは 0.4 ~ 0.63 m/s。**

| 項目 | 値 |
| --- | --- |
| コンテンツ種別 | `data_trend_report` (trend) |
| 分野 | Physics & Mechanics / 物理与力学 (`PH`) |
| サブカテゴリ | Oscillations & Waves / 振动与波 (`PH-07`) |
| 関連計算ツール | 2 |
| 記事 ID | `TRD-03859` |
| ライセンス | MIT © TRANSCEND DATA LLC |

## 主な結論

> 差は単位換算ではなく、0.63 m/s のハード上限による打ち切り。基準組は 0.40 m/s、残り 3 組は 0.63 m/s に張り付き、基準比 +57.5%。

### 本レポートで回答するよくある質問

- **3 組が同じ 0.63 m/s になるのは計算されていないからですか？**
- **0.4 と 0.63 m/s の差は単位換算によるものですか？**
- **定格速度がいくつを超えると上限に達しますか？**
- **8.15 m/s² の地震加速度は設計にそのまま使えますか？**

## 数式・パラメータ対応表

### 入力パラメータ

| 計算ツール | 入力キー | 型 | 既定値 | 単位 | 許容単位 |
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

### 出力結果

| 計算ツール | 出力キー | 単位 | 精度 | 主出力 |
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

### 主要数式（src/ の steps から抽出）

| 計算ツール | 数式 |
| --- | --- |
| `e11-elevator_safety-07-005--ph-9088` | — |
| `e10-uav_airframe-04-023--ph-8413` | — |

## 関連計算ツール一覧

以下の計算ツールは `src/` に外部依存なしの実装として収録されています。

- **[地震感知・運転管制 · 最寄階停止 低速運転速度計算機](https://www.supercalculator.top/ja/calc/e11-elevator_safety-07-005--ph-9088)** — `PH-9088` / `e11-elevator_safety-07-005--ph-9088`
  - 入力パラメータ: rated_speed (m/s), seismic_accel (m/s2), decel_rate (m/s2), speed_ratio (empty), speed_cap (m/s), floor_height (m), response_delay (s), leveling_time (s)
  - 出力結果: low_speed (m/s), seismic_ratio (1), braking_distance (m), response_distance (m), total_stop_distance (m), stop_time (s), safety_margin (1)
  - 準拠規格: `EXT11-EN8173` · ソース: `src/e11-elevator_safety-07-005--ph-9088.js`, `src/e11-elevator_safety-07-005--ph-9088.py`
- **[構造振動とモード · フラッタ速度 · 周波数誤差 % 計算機](https://www.supercalculator.top/ja/calc/e10-uav_airframe-04-023--ph-8413)** — `PH-8413` / `e10-uav_airframe-04-023--ph-8413`
  - 入力パラメータ: semi_chord (m), torsion_freq (Hz), bending_freq (Hz), mass_per_length (kg/m), air_density (kg/m³), design_dive_speed (m/s), measured_torsion_freq (Hz), required_margin (-)
  - 出力結果: flutter_speed (m/s), flutter_dynamic_pressure (Pa), flutter_margin (-), frequency_error_pct (%), mass_ratio (-), frequency_ratio (-)
  - 準拠規格: `EXT10-DO160G` · ソース: `src/e10-uav_airframe-04-023--ph-8413.js`, `src/e10-uav_airframe-04-023--ph-8413.py`

## リポジトリ構成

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

## 完全レポート

- 完全レポート (データ比較レポート): [https://www.supercalculator.top/ja/insights/ph-07-unit-system-seismic-elevator-low-speed-4-cases](https://www.supercalculator.top/ja/insights/ph-07-unit-system-seismic-elevator-low-speed-4-cases)

## クイック実行

```bash
# sample_cases で全計算ツールを連続実行
node src/run_all.js

# 単一計算ツール（Node、CommonJS）
node -e 'const {calculate}=require("./src/e11-elevator_safety-07-005--ph-9088.js"); console.log(calculate({"rated_speed":1.6,"seismic_accel":0.5,"decel_rate":0.6,"speed_ratio":0.25,"speed_cap":0.63,"floor_height":3,"response_delay":0.5,"leveling_time":1}, {"rated_speed":"m/s","seismic_accel":"m/s2","decel_rate":"m/s2","speed_ratio":"empty","speed_cap":"m/s","floor_height":"m","response_delay":"s","leveling_time":"s"}));'

# 単一計算ツール（Python）
python -c "import runpy; m=runpy.run_path('src/e11-elevator_safety-07-005--ph-9088.py'); print(m['calculate']({'rated_speed': 1.6, 'seismic_accel': 0.5, 'decel_rate': 0.6, 'speed_ratio': 0.25, 'speed_cap': 0.63, 'floor_height': 3, 'response_delay': 0.5, 'leveling_time': 1}, {'rated_speed': 'm/s', 'seismic_accel': 'm/s2', 'decel_rate': 'm/s2', 'speed_ratio': 'empty', 'speed_cap': 'm/s', 'floor_height': 'm', 'response_delay': 's', 'leveling_time': 's'}))"
```

## 引用と DOI

**DOI**: [Zenodo 10.5281/zenodo.25479952](https://doi.org/10.5281/zenodo.25479952) · [Kaggle 10.34740/kaggle/dsv/24674451](https://doi.org/10.34740/kaggle/dsv/24674451) · [HuggingFace 10.57967/hf/12633](https://doi.org/10.57967/hf/12633)

## ライセンス

MIT © TRANSCEND DATA LLC. LICENSE を参照。
