/* eslint-disable */
// Auto-exported from items_workspaces/PH-8413.json -> implementation.js_code
// Calculator PH-8413 | slug e10-uav_airframe-04-023--ph-8413 | https://www.supercalculator.top/calc/e10-uav_airframe-04-023--ph-8413
// Standard ref: EXT10-DO160G
// Pure function, zero external dependencies. Returns { outputs, steps, status, triggered_threshold_index }.

function calculate(inputs, units) {
  const inp = inputs || {};
  const u = units || {};
  const steps = [];
  const FACTORS = {
    semi_chord: { m: 1, cm: 0.01, mm: 0.001, in: 0.0254 },
    torsion_freq: { Hz: 1, kHz: 1000, 'rad/s': 0.15915494309189535 },
    bending_freq: { Hz: 1, kHz: 1000, 'rad/s': 0.15915494309189535 },
    mass_per_length: { 'kg/m': 1, 'g/cm': 0.1, 'lb/ft': 1.4881639435695537 },
    air_density: { 'kg/m³': 1, 'g/cm³': 1000, 'slug/ft³': 515.3788183931962 },
    design_dive_speed: { 'm/s': 1, 'km/h': 0.2777777777777778, kt: 0.5144444444444445, 'ft/s': 0.3048 },
    measured_torsion_freq: { Hz: 1, 'rad/s': 0.15915494309189535 }
  };
  const DEF = { semi_chord: 0.35, torsion_freq: 6, bending_freq: 4, mass_per_length: 8, air_density: 1.225, design_dive_speed: 30, measured_torsion_freq: 5.85, required_margin: 1.2 };
  function toNum(v, d) {
    const n = typeof v === 'number' ? v : parseFloat(v);
    return Number.isFinite(n) ? n : d;
  }
  function readSI(key) {
    const raw = toNum(inp[key], DEF[key]);
    const tb = FACTORS[key];
    const un = u[key];
    let f = 1;
    if (tb && typeof un === 'string' && Object.prototype.hasOwnProperty.call(tb, un)) { f = tb[un]; }
    return { raw: raw, factor: f, si: raw * f };
  }
  function r6(x) { return Math.round(x * 1000000) / 1000000; }

  const bS = readSI('semi_chord');
  const tS = readSI('torsion_freq');
  const hS = readSI('bending_freq');
  const mS = readSI('mass_per_length');
  const rS = readSI('air_density');
  const vS = readSI('design_dive_speed');
  const fS = readSI('measured_torsion_freq');

  let b = bS.si;
  if (!(b > 0.000001)) { b = 0.000001; }
  let fTheta = tS.si;
  if (!(fTheta > 0.000001)) { fTheta = 0.000001; }
  let fH = hS.si;
  if (!(fH >= 0)) { fH = 0; }
  let mPrime = mS.si;
  if (!(mPrime > 0.000000001)) { mPrime = 0.000000001; }
  let rho = rS.si;
  if (!(rho > 0.000000001)) { rho = 0.000000001; }
  let vD = vS.si;
  if (!(vD > 0.000001)) { vD = 0.000001; }
  let fMeas = fS.si;
  if (!(fMeas > 0.000001)) { fMeas = 0.000001; }
  let reqMargin = toNum(inp.required_margin, DEF.required_margin);
  if (!(reqMargin >= 1)) { reqMargin = 1.2; }

  const omegaTheta = 2 * Math.PI * fTheta;
  const sigma = fH / fTheta;
  const mu = mPrime / (Math.PI * rho * b * b);
  let coupling = 1 - sigma * sigma;
  let modeDegenerate = false;
  if (!(coupling > 0.0001)) { coupling = 0.0001; modeDegenerate = true; }
  const rootTerm = Math.sqrt(mu * coupling);
  const vFlutter = b * omegaTheta * rootTerm;
  const qFlutter = 0.5 * rho * vFlutter * vFlutter;
  const margin = vFlutter / vD;
  const freqErr = ((fTheta - fMeas) / fMeas) * 100;
  const absErr = Math.abs(freqErr);

  steps.push({ step_no: 1, key: 'semi_chord', formula: 'b = b_raw * k_unit', substituted: '(' + bS.raw + ' * ' + bS.factor + ')', value: r6(b), unit: 'm' });
  steps.push({ step_no: 2, key: 'torsion_freq', formula: 'f_theta = f_raw * k_unit', substituted: '(' + tS.raw + ' * ' + tS.factor + ')', value: r6(fTheta), unit: 'Hz' });
  steps.push({ step_no: 3, key: 'bending_freq', formula: 'f_h = f_raw * k_unit', substituted: '(' + hS.raw + ' * ' + hS.factor + ')', value: r6(fH), unit: 'Hz' });
  steps.push({ step_no: 4, key: 'mass_per_length', formula: "m' = m_raw * k_unit", substituted: '(' + mS.raw + ' * ' + mS.factor + ')', value: r6(mPrime), unit: 'kg/m' });
  steps.push({ step_no: 5, key: 'air_density', formula: 'rho = rho_raw * k_unit', substituted: '(' + rS.raw + ' * ' + rS.factor + ')', value: r6(rho), unit: 'kg/m^3' });
  steps.push({ step_no: 6, key: 'design_dive_speed', formula: 'V_D = V_raw * k_unit', substituted: '(' + vS.raw + ' * ' + vS.factor + ')', value: r6(vD), unit: 'm/s' });
  steps.push({ step_no: 7, key: 'measured_torsion_freq', formula: 'f_meas = f_raw * k_unit', substituted: '(' + fS.raw + ' * ' + fS.factor + ')', value: r6(fMeas), unit: 'Hz' });
  steps.push({ step_no: 8, key: 'omega_theta', formula: 'omega_theta = 2*pi*f_theta', substituted: '(2*3.141592654*' + r6(fTheta) + ')', value: r6(omegaTheta), unit: 'rad/s' });
  steps.push({ step_no: 9, key: 'frequency_ratio', formula: 'sigma = f_h / f_theta', substituted: '(' + r6(fH) + '/' + r6(fTheta) + ')', value: r6(sigma), unit: '' });
  steps.push({ step_no: 10, key: 'mass_ratio', formula: "mu = m' / (pi*rho*b^2)", substituted: '(' + r6(mPrime) + '/(3.141592654*' + r6(rho) + '*' + r6(b) + '^2))', value: r6(mu), unit: '' });
  steps.push({ step_no: 11, key: 'coupling', formula: 'cpl = max(1 - sigma^2, 1e-4)', substituted: '(1-' + r6(sigma) + '^2)', value: r6(coupling), unit: '' });
  steps.push({ step_no: 12, key: 'flutter_speed', formula: 'V_f = b*omega_theta*sqrt(mu*cpl)', substituted: '(' + r6(b) + '*' + r6(omegaTheta) + '*sqrt(' + r6(mu) + '*' + r6(coupling) + '))', value: r6(vFlutter), unit: 'm/s' });
  steps.push({ step_no: 13, key: 'flutter_dynamic_pressure', formula: 'q_f = 0.5*rho*V_f^2', substituted: '(0.5*' + r6(rho) + '*' + r6(vFlutter) + '^2)', value: r6(qFlutter), unit: 'Pa' });
  steps.push({ step_no: 14, key: 'flutter_margin', formula: 'M = V_f / V_D', substituted: '(' + r6(vFlutter) + '/' + r6(vD) + ')', value: r6(margin), unit: '' });
  steps.push({ step_no: 15, key: 'frequency_error_pct', formula: 'err = (f_theta - f_meas)/f_meas*100', substituted: '(' + r6(fTheta) + '-' + r6(fMeas) + ')/' + r6(fMeas) + '*100', value: r6(freqErr), unit: '%' });

  let level = 0;
  if (margin < 1) { level = 2; } else if (margin < reqMargin) { level = 1; }
  if (absErr > 10) { level = Math.max(level, 2); } else if (absErr > 5) { level = Math.max(level, 1); }
  if (modeDegenerate) { level = 1; }
  const status = level === 0 ? 'safe' : (level === 1 ? 'warning' : 'critical');

  return {
    outputs: {
      flutter_speed: r6(vFlutter),
      flutter_dynamic_pressure: r6(qFlutter),
      flutter_margin: r6(margin),
      frequency_error_pct: r6(freqErr),
      mass_ratio: r6(mu),
      frequency_ratio: r6(sigma)
    },
    steps: steps,
    status: status,
    triggered_threshold_index: level
  };
}

module.exports = { calculate };
