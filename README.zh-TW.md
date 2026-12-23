[English](README.md) | [简体中文](README.zh-CN.md) | **繁體中文** | [日本語](README.ja.md) | [Français](README.fr.md) | [Español](README.es.md)

# 0.4 與 0.63 m/s：4 組單位口徑實測，3 組直接頂到上限，差出 57.5%

[![Domain](https://img.shields.io/badge/domain-Physics-%26-Mechanics-2563EB)](https://www.supercalculator.top) [![Sub-category](https://img.shields.io/badge/sub-PH-07-0F172A)](https://www.supercalculator.top) [![Zenodo](https://img.shields.io/badge/Zenodo-DOI_10%2E5281%2Fzenodo%2E25479952-blue)](https://doi.org/10.5281/zenodo.25479952) [![Kaggle](https://img.shields.io/badge/Kaggle-DOI_10%2E34740%2Fkaggle%2Fdsv%2F24674451-20BEFF)](https://doi.org/10.34740/kaggle/dsv/24674451) [![HuggingFace](https://img.shields.io/badge/HuggingFace-DOI_10%2E57967%2Fhf%2F12633-FFD21E)](https://doi.org/10.57967/hf/12633)

**DOI**: [Zenodo 10.5281/zenodo.25479952](https://doi.org/10.5281/zenodo.25479952) · [Kaggle 10.34740/kaggle/dsv/24674451](https://doi.org/10.34740/kaggle/dsv/24674451) · [HuggingFace 10.57967/hf/12633](https://doi.org/10.57967/hf/12633)

> 可透過上方三個已註冊 DOI 引用或下載本儲存庫。

**以地震感知與執行管制 · 就近停靠 · 低速執行速度為錨點，沿單位口徑掃描 4 組可復現引數，實測區間 0.4 ~ 0.63 m/s。**

| 項目 | 值 |
| --- | --- |
| 內容類型 | `data_trend_report` (trend) |
| 所屬領域 | Physics & Mechanics / 物理与力学 (`PH`) |
| 二級子類 | Oscillations & Waves / 振动与波 (`PH-07`) |
| 關聯算子 | 2 |
| 文章 ID | `TRD-03859` |
| 授權條款 | MIT © TRANSCEND DATA LLC |

## 核心結論

> 差異不是單位換算造成的，而是 0.63 m/s 的硬上限截斷造成的：基準組 0.40 m/s 未觸頂，其餘三組全部被壓回 0.63 m/s，相對基準 +57.5%。

### 完整報告中的高頻問題

- **為什麼三組結果都是 0.63 m/s，看起來像沒算？**
- **0.4 與 0.63 m/s 的差異是單位換算造成的嗎？**
- **額定速度要多大才會觸發上限？**
- **8.15 m/s² 的抗震加速度能直接用於設計嗎？**

## 公式與參數對照表

### 輸入參數

| 算子 | 入參鍵 | 類型 | 預設值 | 單位 | 允許單位 |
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

### 輸出結果

| 算子 | 出參鍵 | 單位 | 精度 | 主輸出 |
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

### 核心公式（摘自 src/ 分步計算）

| 算子 | 公式 |
| --- | --- |
| `e11-elevator_safety-07-005--ph-9088` | — |
| `e10-uav_airframe-04-023--ph-8413` | — |

## 關聯算子清單

下列算子均在 `src/` 中提供真實、零外部依賴的實作。

- **[地震感知與執行管制 · 就近停靠低速執行速度計算器](https://www.supercalculator.top/zh-tw/calc/e11-elevator_safety-07-005--ph-9088)** — `PH-9088` / `e11-elevator_safety-07-005--ph-9088`
  - 輸入參數: rated_speed (m/s), seismic_accel (m/s2), decel_rate (m/s2), speed_ratio (empty), speed_cap (m/s), floor_height (m), response_delay (s), leveling_time (s)
  - 輸出結果: low_speed (m/s), seismic_ratio (1), braking_distance (m), response_distance (m), total_stop_distance (m), stop_time (s), safety_margin (1)
  - 標準依據: `EXT11-EN8173` · 原始碼: `src/e11-elevator_safety-07-005--ph-9088.js`, `src/e11-elevator_safety-07-005--ph-9088.py`
- **[結構振動與模態 · 顫振速度 · 頻率誤差 % 計算器](https://www.supercalculator.top/zh-tw/calc/e10-uav_airframe-04-023--ph-8413)** — `PH-8413` / `e10-uav_airframe-04-023--ph-8413`
  - 輸入參數: semi_chord (m), torsion_freq (Hz), bending_freq (Hz), mass_per_length (kg/m), air_density (kg/m³), design_dive_speed (m/s), measured_torsion_freq (Hz), required_margin (-)
  - 輸出結果: flutter_speed (m/s), flutter_dynamic_pressure (Pa), flutter_margin (-), frequency_error_pct (%), mass_ratio (-), frequency_ratio (-)
  - 標準依據: `EXT10-DO160G` · 原始碼: `src/e10-uav_airframe-04-023--ph-8413.js`, `src/e10-uav_airframe-04-023--ph-8413.py`

## 儲存庫結構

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

## 完整報告

- 完整報告 (資料對比報告): [https://www.supercalculator.top/zh-tw/insights/ph-07-unit-system-seismic-elevator-low-speed-4-cases](https://www.supercalculator.top/zh-tw/insights/ph-07-unit-system-seismic-elevator-low-speed-4-cases)

## 快速執行

```bash
# 用 sample_cases 串聯執行全部算子
node src/run_all.js

# 單一算子（Node，CommonJS）
node -e 'const {calculate}=require("./src/e11-elevator_safety-07-005--ph-9088.js"); console.log(calculate({"rated_speed":1.6,"seismic_accel":0.5,"decel_rate":0.6,"speed_ratio":0.25,"speed_cap":0.63,"floor_height":3,"response_delay":0.5,"leveling_time":1}, {"rated_speed":"m/s","seismic_accel":"m/s2","decel_rate":"m/s2","speed_ratio":"empty","speed_cap":"m/s","floor_height":"m","response_delay":"s","leveling_time":"s"}));'

# 單一算子（Python）
python -c "import runpy; m=runpy.run_path('src/e11-elevator_safety-07-005--ph-9088.py'); print(m['calculate']({'rated_speed': 1.6, 'seismic_accel': 0.5, 'decel_rate': 0.6, 'speed_ratio': 0.25, 'speed_cap': 0.63, 'floor_height': 3, 'response_delay': 0.5, 'leveling_time': 1}, {'rated_speed': 'm/s', 'seismic_accel': 'm/s2', 'decel_rate': 'm/s2', 'speed_ratio': 'empty', 'speed_cap': 'm/s', 'floor_height': 'm', 'response_delay': 's', 'leveling_time': 's'}))"
```

## 引用與 DOI

**DOI**: [Zenodo 10.5281/zenodo.25479952](https://doi.org/10.5281/zenodo.25479952) · [Kaggle 10.34740/kaggle/dsv/24674451](https://doi.org/10.34740/kaggle/dsv/24674451) · [HuggingFace 10.57967/hf/12633](https://doi.org/10.57967/hf/12633)

## 授權條款

MIT © TRANSCEND DATA LLC. 詳見 LICENSE。
