# Auto-exported from items_workspaces/PH-8413.json -> implementation.python_code
# Calculator PH-8413 | slug e10-uav_airframe-04-023--ph-8413 | https://www.supercalculator.top/calc/e10-uav_airframe-04-023--ph-8413
# Standard ref: EXT10-DO160G
# Pure function, zero external dependencies. Returns { outputs, steps, status, triggered_threshold_index }.

import math


def calculate(inputs: dict, units: dict) -> dict:
    inp = inputs if isinstance(inputs, dict) else {}
    u = units if isinstance(units, dict) else {}
    steps = []
    factors = {
        'semi_chord': {'m': 1.0, 'cm': 0.01, 'mm': 0.001, 'in': 0.0254},
        'torsion_freq': {'Hz': 1.0, 'kHz': 1000.0, 'rad/s': 0.15915494309189535},
        'bending_freq': {'Hz': 1.0, 'kHz': 1000.0, 'rad/s': 0.15915494309189535},
        'mass_per_length': {'kg/m': 1.0, 'g/cm': 0.1, 'lb/ft': 1.4881639435695537},
        'air_density': {'kg/m\u00b3': 1.0, 'g/cm\u00b3': 1000.0, 'slug/ft\u00b3': 515.3788183931962},
        'design_dive_speed': {'m/s': 1.0, 'km/h': 0.2777777777777778, 'kt': 0.5144444444444445, 'ft/s': 0.3048},
        'measured_torsion_freq': {'Hz': 1.0, 'rad/s': 0.15915494309189535}
    }
    defaults = {
        'semi_chord': 0.35,
        'torsion_freq': 6.0,
        'bending_freq': 4.0,
        'mass_per_length': 8.0,
        'air_density': 1.225,
        'design_dive_speed': 30.0,
        'measured_torsion_freq': 5.85,
        'required_margin': 1.2
    }

    def to_num(v, d):
        try:
            n = float(v)
        except (TypeError, ValueError):
            return float(d)
        if math.isnan(n) or math.isinf(n):
            return float(d)
        return n

    def read_si(key):
        raw = to_num(inp.get(key, defaults[key]), defaults[key])
        tb = factors.get(key)
        un = u.get(key)
        f = 1.0
        if tb is not None and isinstance(un, str) and un in tb:
            f = tb[un]
        return {'raw': raw, 'factor': f, 'si': raw * f}

    def r6(x):
        return round(x, 6)

    b_s = read_si('semi_chord')
    t_s = read_si('torsion_freq')
    h_s = read_si('bending_freq')
    m_s = read_si('mass_per_length')
    r_s = read_si('air_density')
    v_s = read_si('design_dive_speed')
    f_s = read_si('measured_torsion_freq')

    b = b_s['si']
    if not (b > 0.000001):
        b = 0.000001
    f_theta = t_s['si']
    if not (f_theta > 0.000001):
        f_theta = 0.000001
    f_h = h_s['si']
    if not (f_h >= 0):
        f_h = 0.0
    m_prime = m_s['si']
    if not (m_prime > 0.000000001):
        m_prime = 0.000000001
    rho = r_s['si']
    if not (rho > 0.000000001):
        rho = 0.000000001
    v_d = v_s['si']
    if not (v_d > 0.000001):
        v_d = 0.000001
    f_meas = f_s['si']
    if not (f_meas > 0.000001):
        f_meas = 0.000001
    req_margin = to_num(inp.get('required_margin', defaults['required_margin']), defaults['required_margin'])
    if not (req_margin >= 1):
        req_margin = 1.2

    omega_theta = 2.0 * math.pi * f_theta
    sigma = f_h / f_theta
    mu = m_prime / (math.pi * rho * b * b)
    coupling = 1.0 - sigma * sigma
    mode_degenerate = False
    if not (coupling > 0.0001):
        coupling = 0.0001
        mode_degenerate = True
    root_term = math.sqrt(mu * coupling)
    v_flutter = b * omega_theta * root_term
    q_flutter = 0.5 * rho * v_flutter * v_flutter
    margin = v_flutter / v_d
    freq_err = ((f_theta - f_meas) / f_meas) * 100.0
    abs_err = abs(freq_err)

    steps.append({'step_no': 1, 'key': 'semi_chord', 'formula': 'b = b_raw * k_unit', 'substituted': '(' + str(b_s['raw']) + ' * ' + str(b_s['factor']) + ')', 'value': r6(b), 'unit': 'm'})
    steps.append({'step_no': 2, 'key': 'torsion_freq', 'formula': 'f_theta = f_raw * k_unit', 'substituted': '(' + str(t_s['raw']) + ' * ' + str(t_s['factor']) + ')', 'value': r6(f_theta), 'unit': 'Hz'})
    steps.append({'step_no': 3, 'key': 'bending_freq', 'formula': 'f_h = f_raw * k_unit', 'substituted': '(' + str(h_s['raw']) + ' * ' + str(h_s['factor']) + ')', 'value': r6(f_h), 'unit': 'Hz'})
    steps.append({'step_no': 4, 'key': 'mass_per_length', 'formula': "m' = m_raw * k_unit", 'substituted': '(' + str(m_s['raw']) + ' * ' + str(m_s['factor']) + ')', 'value': r6(m_prime), 'unit': 'kg/m'})
    steps.append({'step_no': 5, 'key': 'air_density', 'formula': 'rho = rho_raw * k_unit', 'substituted': '(' + str(r_s['raw']) + ' * ' + str(r_s['factor']) + ')', 'value': r6(rho), 'unit': 'kg/m^3'})
    steps.append({'step_no': 6, 'key': 'design_dive_speed', 'formula': 'V_D = V_raw * k_unit', 'substituted': '(' + str(v_s['raw']) + ' * ' + str(v_s['factor']) + ')', 'value': r6(v_d), 'unit': 'm/s'})
    steps.append({'step_no': 7, 'key': 'measured_torsion_freq', 'formula': 'f_meas = f_raw * k_unit', 'substituted': '(' + str(f_s['raw']) + ' * ' + str(f_s['factor']) + ')', 'value': r6(f_meas), 'unit': 'Hz'})
    steps.append({'step_no': 8, 'key': 'omega_theta', 'formula': 'omega_theta = 2*pi*f_theta', 'substituted': '(2*3.141592654*' + str(r6(f_theta)) + ')', 'value': r6(omega_theta), 'unit': 'rad/s'})
    steps.append({'step_no': 9, 'key': 'frequency_ratio', 'formula': 'sigma = f_h / f_theta', 'substituted': '(' + str(r6(f_h)) + '/' + str(r6(f_theta)) + ')', 'value': r6(sigma), 'unit': ''})
    steps.append({'step_no': 10, 'key': 'mass_ratio', 'formula': "mu = m' / (pi*rho*b^2)", 'substituted': '(' + str(r6(m_prime)) + '/(3.141592654*' + str(r6(rho)) + '*' + str(r6(b)) + '^2))', 'value': r6(mu), 'unit': ''})
    steps.append({'step_no': 11, 'key': 'coupling', 'formula': 'cpl = max(1 - sigma^2, 1e-4)', 'substituted': '(1-' + str(r6(sigma)) + '^2)', 'value': r6(coupling), 'unit': ''})
    steps.append({'step_no': 12, 'key': 'flutter_speed', 'formula': 'V_f = b*omega_theta*sqrt(mu*cpl)', 'substituted': '(' + str(r6(b)) + '*' + str(r6(omega_theta)) + '*sqrt(' + str(r6(mu)) + '*' + str(r6(coupling)) + '))', 'value': r6(v_flutter), 'unit': 'm/s'})
    steps.append({'step_no': 13, 'key': 'flutter_dynamic_pressure', 'formula': 'q_f = 0.5*rho*V_f^2', 'substituted': '(0.5*' + str(r6(rho)) + '*' + str(r6(v_flutter)) + '^2)', 'value': r6(q_flutter), 'unit': 'Pa'})
    steps.append({'step_no': 14, 'key': 'flutter_margin', 'formula': 'M = V_f / V_D', 'substituted': '(' + str(r6(v_flutter)) + '/' + str(r6(v_d)) + ')', 'value': r6(margin), 'unit': ''})
    steps.append({'step_no': 15, 'key': 'frequency_error_pct', 'formula': 'err = (f_theta - f_meas)/f_meas*100', 'substituted': '(' + str(r6(f_theta)) + '-' + str(r6(f_meas)) + ')/' + str(r6(f_meas)) + '*100', 'value': r6(freq_err), 'unit': '%'})

    level = 0
    if margin < 1:
        level = 2
    elif margin < req_margin:
        level = 1
    if abs_err > 10:
        level = max(level, 2)
    elif abs_err > 5:
        level = max(level, 1)
    if mode_degenerate:
        level = 1
    status = 'safe' if level == 0 else ('warning' if level == 1 else 'critical')

    return {
        'outputs': {
            'flutter_speed': r6(v_flutter),
            'flutter_dynamic_pressure': r6(q_flutter),
            'flutter_margin': r6(margin),
            'frequency_error_pct': r6(freq_err),
            'mass_ratio': r6(mu),
            'frequency_ratio': r6(sigma)
        },
        'steps': steps,
        'status': status,
        'triggered_threshold_index': level
    }


if __name__ == '__main__':
    import json
    print(json.dumps(calculate({'semi_chord': 0.35, 'torsion_freq': 6, 'bending_freq': 4, 'mass_per_length': 8, 'air_density': 1.225, 'design_dive_speed': 30, 'measured_torsion_freq': 5.85, 'required_margin': 1.2}, {'semi_chord': 'm', 'torsion_freq': 'Hz', 'bending_freq': 'Hz', 'mass_per_length': 'kg/m', 'air_density': 'kg/m³', 'design_dive_speed': 'm/s', 'measured_torsion_freq': 'Hz'}), ensure_ascii=False, indent=2))
