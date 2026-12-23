/* eslint-disable */
// Auto-exported from items_workspaces/PH-9088.json -> implementation.js_code
// Calculator PH-9088 | slug e11-elevator_safety-07-005--ph-9088 | https://www.supercalculator.top/calc/e11-elevator_safety-07-005--ph-9088
// Standard ref: EXT11-EN8173
// Pure function, zero external dependencies. Returns { outputs, steps, status, triggered_threshold_index }.

function calculate(inputs, units) {
  const G = 9.80665;
  const inp = inputs || {};
  const u = units || {};
  const num = (v, d) => (typeof v === 'number' && isFinite(v)) ? v : d;

  const speedFactors = { 'm/s': 1, 'm/min': 1 / 60, 'ft/min': 0.3048 / 60, 'km/h': 1 / 3.6 };
  const accelFactors = { 'm/s2': 1, 'g': G, 'gal': 0.01, 'ft/s2': 0.3048 };
  const lengthFactors = { 'm': 1, 'mm': 0.001, 'ft': 0.3048, 'in': 0.0254 };
  const timeFactors = { 's': 1, 'ms': 0.001, 'min': 60 };

  const ratedSpeedRaw = num(inp.rated_speed, 1.6);
  const seismicAccelRaw = num(inp.seismic_accel, 1.5);
  const decelRateRaw = num(inp.decel_rate, 0.6);
  const speedRatioRaw = num(inp.speed_ratio, 0.25);
  const speedCapRaw = num(inp.speed_cap, 0.63);
  const floorHeightRaw = num(inp.floor_height, 3.0);
  const responseDelayRaw = num(inp.response_delay, 0.5);
  const levelingTimeRaw = num(inp.leveling_time, 1.0);

  const ratedSpeed = ratedSpeedRaw * (speedFactors[u.rated_speed] || 1);
  const seismicAccel = seismicAccelRaw * (accelFactors[u.seismic_accel] || 1);
  const decelRate = decelRateRaw * (accelFactors[u.decel_rate] || 1);
  const speedRatio = speedRatioRaw;
  const speedCap = speedCapRaw * (speedFactors[u.speed_cap] || 1);
  const floorHeight = floorHeightRaw * (lengthFactors[u.floor_height] || 1);
  const responseDelay = responseDelayRaw * (timeFactors[u.response_delay] || 1);
  const levelingTime = levelingTimeRaw * (timeFactors[u.leveling_time] || 1);

  const safeRated = Math.max(ratedSpeed, 1e-6);
  const safeDecel = Math.max(decelRate, 1e-6);
  const safeFloor = Math.max(floorHeight, 1e-6);
  const safeRatio = Math.min(Math.max(speedRatio, 0.01), 1.0);
  const safeCap = Math.max(speedCap, 1e-6);

  const steps = [];
  let n = 1;

  steps.push({ step_no: n++, key: 'rated_speed', formula: 'v_rated = v_in * k_unit', substituted: String(ratedSpeedRaw) + ' * ' + String(speedFactors[u.rated_speed] || 1), value: ratedSpeed, unit: 'm/s' });
  steps.push({ step_no: n++, key: 'seismic_accel', formula: 'a = a_in * k_unit', substituted: String(seismicAccelRaw) + ' * ' + String(accelFactors[u.seismic_accel] || 1), value: seismicAccel, unit: 'm/s2' });
  steps.push({ step_no: n++, key: 'decel_rate', formula: 'a_d = a_d_in * k_unit', substituted: String(decelRateRaw) + ' * ' + String(accelFactors[u.decel_rate] || 1), value: decelRate, unit: 'm/s2' });
  steps.push({ step_no: n++, key: 'floor_height', formula: 'h = h_in * k_unit', substituted: String(floorHeightRaw) + ' * ' + String(lengthFactors[u.floor_height] || 1), value: floorHeight, unit: 'm' });
  steps.push({ step_no: n++, key: 'response_delay', formula: 't_r = t_r_in * k_unit', substituted: String(responseDelayRaw) + ' * ' + String(timeFactors[u.response_delay] || 1), value: responseDelay, unit: 's' });

  const seismicRatio = seismicAccel / G;
  steps.push({ step_no: n++, key: 'seismic_ratio', formula: 'r = a / g', substituted: String(seismicAccel) + ' / ' + String(G), value: seismicRatio, unit: '1' });

  const lowSpeed = Math.min(safeRated * safeRatio, safeCap);
  steps.push({ step_no: n++, key: 'low_speed', formula: 'v_low = min(v_rated * k, v_cap)', substituted: 'min(' + String(safeRated) + ' * ' + String(safeRatio) + ', ' + String(safeCap) + ')', value: lowSpeed, unit: 'm/s' });

  const brakingDistance = (lowSpeed * lowSpeed) / (2 * safeDecel);
  steps.push({ step_no: n++, key: 'braking_distance', formula: 's_b = v_low^2 / (2 * a_d)', substituted: String(lowSpeed) + '^2 / (2 * ' + String(safeDecel) + ')', value: brakingDistance, unit: 'm' });

  const responseDistance = safeRated * responseDelay;
  steps.push({ step_no: n++, key: 'response_distance', formula: 's_r = v_rated * t_r', substituted: String(safeRated) + ' * ' + String(responseDelay), value: responseDistance, unit: 'm' });

  const totalStopDistance = responseDistance + brakingDistance;
  steps.push({ step_no: n++, key: 'total_stop_distance', formula: 's_t = s_r + s_b', substituted: String(responseDistance) + ' + ' + String(brakingDistance), value: totalStopDistance, unit: 'm' });

  const stopTime = responseDelay + lowSpeed / safeDecel + levelingTime;
  steps.push({ step_no: n++, key: 'stop_time', formula: 't_s = t_r + v_low/a_d + t_lv', substituted: String(responseDelay) + ' + ' + String(lowSpeed) + '/' + String(safeDecel) + ' + ' + String(levelingTime), value: stopTime, unit: 's' });

  const safetyMargin = (safeFloor - totalStopDistance) / safeFloor;
  steps.push({ step_no: n++, key: 'safety_margin', formula: 'm = (h - s_t) / h', substituted: '(' + String(safeFloor) + ' - ' + String(totalStopDistance) + ') / ' + String(safeFloor), value: safetyMargin, unit: '1' });

  let status = 'safe';
  let idx = 0;
  if (seismicRatio >= 0.20 || totalStopDistance > 1.5 * safeFloor) {
    status = 'critical';
    idx = 2;
  } else if (seismicRatio >= 0.10 || totalStopDistance > safeFloor) {
    status = 'warning';
    idx = 1;
  }

  return {
    outputs: {
      low_speed: lowSpeed,
      seismic_ratio: seismicRatio,
      braking_distance: brakingDistance,
      response_distance: responseDistance,
      total_stop_distance: totalStopDistance,
      stop_time: stopTime,
      safety_margin: safetyMargin
    },
    steps: steps,
    status: status,
    triggered_threshold_index: idx
  };
}

module.exports = { calculate };
