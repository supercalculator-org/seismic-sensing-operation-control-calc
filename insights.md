# 0.4 vs 0.63 m/s: Four Unit-System Runs, Three Hit the Ceiling, a 57.5% Spread

> [English](#english) | [简体中文](#简体中文) · [https://www.supercalculator.top/insights/ph-07-unit-system-seismic-elevator-low-speed-4-cases](https://www.supercalculator.top/insights/ph-07-unit-system-seismic-elevator-low-speed-4-cases)

## English

**Scanning four reproducible parameter sets for seismic-sensing elevator low-speed operation returns a measured range of 0.4 to 0.63 m/s.**

> **Key takeaway**: The gap is not unit conversion — it is truncation at a hard 0.63 m/s cap. The baseline lands at 0.40 m/s; the other three are clamped to 0.63 m/s, a 57.5% spread.

## The headline

One seismic-sensing and operation-control logic, four reproducible parameter sets, two distinct outputs: **0.4 m/s and 0.63 m/s**. The baseline (SI) returns 0.40 m/s; the other three are clamped at 0.63 m/s — **+57.5%** versus baseline.

## Measured results

| Case | rated_speed (m/s) | seismic_accel (m/s²) | low_speed output (m/s) | vs baseline |
| --- | --- | --- | --- | --- |
| SI metric | 1.60 | 2.55 | 0.40 | baseline |
| Engineering units | 4.10 | 4.30 | 0.63 | +57.5% |
| Imperial units | 7.00 | 6.40 | 0.63 | +57.5% |
| Mixed units | 9.50 | 8.15 | 0.63 | +57.5% |

All four cases return status `critical`, the same triggered threshold index (2), and the same 12-step evaluation path. **The decision logic is identical — only the output value is rewritten by the cap.**

## Where the difference comes from: truncation, not conversion

The four labels read "SI / engineering / imperial / mixed", but in this run `rated_speed` and `seismic_accel` were both supplied in m/s and m/s². The real variable is the number itself. The chain applies a hard `speed_cap = 0.63 m/s`:

- Baseline: 1.60 × 0.25 = 0.40 m/s — under the cap;
- Engineering: 4.10 × 0.25 = 1.03 m/s — over;
- Imperial: 7.00 × 0.25 = 1.75 m/s — over;
- Mixed: 9.50 × 0.25 = 2.38 m/s — over.

Everything above the cap collapses to 0.63 m/s. Practical reading: **once rated speed exceeds roughly 2.52 m/s, raising it further no longer changes the nearest-floor low-speed operation value.** That is a deliberate safety guardrail, not a calculation error and not a unit-system artifact.

## Extreme-condition boundary reference

The "mixed units" case uses `seismic_accel = 8.15 m/s²` (about 0.83 g), far beyond typical building design levels. Treat it as an **extreme-condition boundary reference** used only to verify cap behaviour — not as a basis for equipment selection. The "imperial units" case at 6.40 m/s² (about 0.65 g) is likewise a high-intensity stress test.

## Reproduce it

Open [Seismic sensing and operation control · nearest floor landing · low-speed operation m/s](https://www.supercalculator.top/calc/e11-elevator_safety-07-005--ph-9088), keep `decel_rate = 0.6`, `speed_ratio = 0.25`, `speed_cap = 0.63`, `floor_height = 3`, `response_delay = 0.5`, `leveling_time = 1` fixed, and vary only `rated_speed` and `seismic_accel`. For the vibration side of the same domain, compare [Structural vibration and modes · flutter speed · frequency error %](https://www.supercalculator.top/calc/e10-uav_airframe-04-023--ph-8413).

## Unit-hygiene note

Before comparing across unit systems, confirm that the declared unit in each input field matches the number you typed. Here the four labels are grouping labels while the actual input units were identical — so every bit of the spread comes from the value and the cap, not from conversion. That is precisely where unit-system comparisons are most often misread.

## FAQ

### Why do three cases return the same 0.63 m/s — did the calculator fail?

No. The `speed_cap = 0.63 m/s` clamps them. Their rated_speed × speed_ratio products are 1.03, 1.75 and 2.38 m/s, all above the cap, so all three collapse to 0.63 m/s. The 12-step evaluation still runs in full.

### Is the 0.4 vs 0.63 m/s gap caused by unit conversion?

No. All four cases supplied m/s and m/s². The labels are grouping labels only. The gap comes from whether the value crosses the 0.63 m/s cap, which is a truncation effect, not a conversion factor.

### How high must rated speed be to hit the cap?

With speed_ratio = 0.25 and speed_cap = 0.63 m/s, any rated_speed above about 2.52 m/s saturates. Beyond that point, increasing rated speed no longer changes the low-speed operation value.

### Can the 8.15 m/s² seismic acceleration be used for design?

No. At roughly 0.83 g it is an extreme-condition boundary reference, included only to demonstrate cap behaviour. Real projects should use the site-specific design acceleration from the applicable code.

---

## 简体中文

**以地震感知与运行管制 · 就近停靠 · 低速运行速度为锚点，沿单位口径扫描 4 组可复现参数，实测区间 0.4 ~ 0.63 m/s。**

> **核心结论**：差异不是单位换算造成的，而是 0.63 m/s 的硬上限截断造成的：基准组 0.40 m/s 未触顶，其余三组全部被压回 0.63 m/s，相对基准 +57.5%。

## 结论先行

同一套地震感知与运行管制逻辑，在 4 组可复现参数下跑出 **0.4 m/s 与 0.63 m/s** 两个值：基准组（SI 国际单位制）输出 0.40 m/s，其余三组全部顶到 0.63 m/s，相对基准 **+57.5%**。

## 实测数据表

| 组别 | rated_speed (m/s) | seismic_accel (m/s²) | low_speed 输出 (m/s) | 相对基准 |
| --- | --- | --- | --- | --- |
| SI 国际单位制 | 1.60 | 2.55 | 0.40 | 基准 |
| 工程常用单位 | 4.10 | 4.30 | 0.63 | +57.5% |
| 英制单位 | 7.00 | 6.40 | 0.63 | +57.5% |
| 混合口径 | 9.50 | 8.15 | 0.63 | +57.5% |

四组状态均为 `critical`，触发阈值索引一致（第 2 档），计算步数均为 12 步——说明**判定路径完全相同，只有输出值被上限改写**。

## 差异来自哪里：不是换算，是截断

四组的单位标签写作「SI / 工程常用 / 英制 / 混合」，但本次实跑中 `rated_speed`、`seismic_accel` 的输入单位均为 m/s 与 m/s²，真正的变量是数值本身。计算链中 `speed_cap = 0.63 m/s` 是硬上限：

- 基准组：1.60 × 0.25 = 0.40 m/s，未触顶；
- 工程常用：4.10 × 0.25 = 1.03 m/s，越界；
- 英制：7.00 × 0.25 = 1.75 m/s，越界；
- 混合口径：9.50 × 0.25 = 2.38 m/s，越界。

越界后统一被压回 0.63 m/s。这意味着：**一旦额定速度超过约 2.52 m/s，继续加大额定速度不会改变就近停靠的低速运行速度**——这是设计上的安全护栏，不是计算误差，也不是单位制差异。

## 极端工况边界参考

「混合口径」组的 `seismic_accel = 8.15 m/s²`（约 0.83 g）已远超常规建筑抗震设防量级，属于**极端工况边界参考**，仅用于验证上限截断行为，不应作为工程选型依据。同理，「英制单位」组 6.40 m/s²（约 0.65 g）亦属高烈度压力测试区间。

## 怎么复现

打开 [地震感知与运行管制 · 就近停靠 · 低速运行速度 m/s](https://www.supercalculator.top/zh-cn/calc/e11-elevator_safety-07-005--ph-9088)，保持 `decel_rate = 0.6`、`speed_ratio = 0.25`、`speed_cap = 0.63`、`floor_height = 3`、`response_delay = 0.5`、`leveling_time = 1` 不变，只改 `rated_speed` 与 `seismic_accel`，即可复现上表。振动侧的口径可对照 [结构振动与模态 · 颤振速度 · 频率误差 %](https://www.supercalculator.top/zh-cn/calc/e10-uav_airframe-04-023--ph-8413)。

## 口径提醒

跨单位制对比时，务必先确认输入框声明的单位与填入数值是否匹配。本次四组标签为口径分组，实际输入单位一致，因此差异全部来自数值与上限截断，而非单位换算——这正是「单位口径」类对比最容易误读的地方。

## 常见问题

### 为什么三组结果都是 0.63 m/s，看起来像没算？

不是没算，而是被 `speed_cap = 0.63 m/s` 截断了。三组的 rated_speed × speed_ratio 分别为 1.03、1.75、2.38 m/s，全部超过上限，因此统一输出 0.63 m/s。计算步数仍为 12 步，判定路径完整执行。

### 0.4 与 0.63 m/s 的差异是单位换算造成的吗？

不是。四组输入单位均为 m/s 与 m/s²，标签只是口径分组。差异来自数值本身是否越过 0.63 m/s 上限，属于截断效应，而非换算系数差异。

### 额定速度要多大才会触发上限？

在 speed_ratio = 0.25、speed_cap = 0.63 m/s 的条件下，rated_speed 超过约 2.52 m/s 即触顶。此后继续提高额定速度，就近停靠的低速运行速度不再变化。

### 8.15 m/s² 的抗震加速度能直接用于设计吗？

不能。该值约 0.83 g，属于极端工况边界参考，仅用于验证上限截断行为。实际工程应使用项目所在地的抗震设防加速度取值。

---

Full report / 完整报告: [https://www.supercalculator.top/insights/ph-07-unit-system-seismic-elevator-low-speed-4-cases](https://www.supercalculator.top/insights/ph-07-unit-system-seismic-elevator-low-speed-4-cases)
