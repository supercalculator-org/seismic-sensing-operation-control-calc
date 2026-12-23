# Auto-exported from items_workspaces/PH-9088.json -> implementation.python_code
# Calculator PH-9088 | slug e11-elevator_safety-07-005--ph-9088 | https://www.supercalculator.top/calc/e11-elevator_safety-07-005--ph-9088
# Standard ref: EXT11-EN8173
# Pure function, zero external dependencies. Returns { outputs, steps, status, triggered_threshold_index }.

import math

def calculate(inputs: dict, units: dict) -> dict:
    G = 9.80665
    inp = inputs or {}
    u = units or {}

    def num(v, d):
        if isinstance(v, (int, float)) and math.isfinite(v):
            return float(v)
        return float(d)

    speed_factors = {"m/s": 1.0, "m/min": 1.0 / 60.0, "ft/min": 0.3048 / 60.0, "km/h": 1.0 / 3.6}
    accel_factors = {"m/s2": 1.0, "g": G, "gal": 0.01, "ft/s2": 0.3048}
    length_factors = {"m": 1.0, "mm": 0.001, "ft": 0.3048, "in": 0.0254}
    time_factors = {"s": 1.0, "ms": 0.001, "min": 60.0}

    rated_speed_raw = num(inp.get("rated_speed"), 1.6)
    seismic_accel_raw = num(inp.get("seismic_accel"), 1.5)
    decel_rate_raw = num(inp.get("decel_rate"), 0.6)
    speed_ratio_raw = num(inp.get("speed_ratio"), 0.25)
    speed_cap_raw = num(inp.get("speed_cap"), 0.63)
    floor_height_raw = num(inp.get("floor_height"), 3.0)
    response_delay_raw = num(inp.get("response_delay"), 0.5)
    leveling_time_raw = num(inp.get("leveling_time"), 1.0)

    rated_speed = rated_speed_raw * speed_factors.get(u.get("rated_speed"), 1.0)
    seismic_accel = seismic_accel_raw * accel_factors.get(u.get("seismic_accel"), 1.0)
    decel_rate = decel_rate_raw * accel_factors.get(u.get("decel_rate"), 1.0)
    speed_ratio = speed_ratio_raw
    speed_cap = speed_cap_raw * speed_factors.get(u.get("speed_cap"), 1.0)
    floor_height = floor_height_raw * length_factors.get(u.get("floor_height"), 1.0)
    response_delay = response_delay_raw * time_factors.get(u.get("response_delay"), 1.0)
    leveling_time = leveling_time_raw * time_factors.get(u.get("leveling_time"), 1.0)

    safe_rated = max(rated_speed, 1e-6)
    safe_decel = max(decel_rate, 1e-6)
    safe_floor = max(floor_height, 1e-6)
    safe_ratio = min(max(speed_ratio, 0.01), 1.0)
    safe_cap = max(speed_cap, 1e-6)

    steps = []
    n = 1

    steps.append({"step_no": n, "key": "rated_speed", "formula": "v_rated = v_in * k_unit", "substituted": str(rated_speed_raw) + " * " + str(speed_factors.get(u.get("rated_speed"), 1.0)), "value": rated_speed, "unit": "m/s"})
    n += 1
    steps.append({"step_no": n, "key": "seismic_accel", "formula": "a = a_in * k_unit", "substituted": str(seismic_accel_raw) + " * " + str(accel_factors.get(u.get("seismic_accel"), 1.0)), "value": seismic_accel, "unit": "m/s2"})
    n += 1
    steps.append({"step_no": n, "key": "decel_rate", "formula": "a_d = a_d_in * k_unit", "substituted": str(decel_rate_raw) + " * " + str(accel_factors.get(u.get("decel_rate"), 1.0)), "value": decel_rate, "unit": "m/s2"})
    n += 1
    steps.append({"step_no": n, "key": "floor_height", "formula": "h = h_in * k_unit", "substituted": str(floor_height_raw) + " * " + str(length_factors.get(u.get("floor_height"), 1.0)), "value": floor_height, "unit": "m"})
    n += 1
    steps.append({"step_no": n, "key": "response_delay", "formula": "t_r = t_r_in * k_unit", "substituted": str(response_delay_raw) + " * " + str(time_factors.get(u.get("response_delay"), 1.0)), "value": response_delay, "unit": "s"})
    n += 1

    seismic_ratio = seismic_accel / G
    steps.append({"step_no": n, "key": "seismic_ratio", "formula": "r = a / g", "substituted": str(seismic_accel) + " / " + str(G), "value": seismic_ratio, "unit": "1"})
    n += 1

    low_speed = min(safe_rated * safe_ratio, safe_cap)
    steps.append({"step_no": n, "key": "low_speed", "formula": "v_low = min(v_rated * k, v_cap)", "substituted": "min(" + str(safe_rated) + " * " + str(safe_ratio) + ", " + str(safe_cap) + ")", "value": low_speed, "unit": "m/s"})
    n += 1

    braking_distance = (low_speed * low_speed) / (2.0 * safe_decel)
    steps.append({"step_no": n, "key": "braking_distance", "formula": "s_b = v_low^2 / (2 * a_d)", "substituted": str(low_speed) + "^2 / (2 * " + str(safe_decel) + ")", "value": braking_distance, "unit": "m"})
    n += 1

    response_distance = safe_rated * response_delay
    steps.append({"step_no": n, "key": "response_distance", "formula": "s_r = v_rated * t_r", "substituted": str(safe_rated) + " * " + str(response_delay), "value": response_distance, "unit": "m"})
    n += 1

    total_stop_distance = response_distance + braking_distance
    steps.append({"step_no": n, "key": "total_stop_distance", "formula": "s_t = s_r + s_b", "substituted": str(response_distance) + " + " + str(braking_distance), "value": total_stop_distance, "unit": "m"})
    n += 1

    stop_time = response_delay + low_speed / safe_decel + leveling_time
    steps.append({"step_no": n, "key": "stop_time", "formula": "t_s = t_r + v_low/a_d + t_lv", "substituted": str(response_delay) + " + " + str(low_speed) + "/" + str(safe_decel) + " + " + str(leveling_time), "value": stop_time, "unit": "s"})
    n += 1

    safety_margin = (safe_floor - total_stop_distance) / safe_floor
    steps.append({"step_no": n, "key": "safety_margin", "formula": "m = (h - s_t) / h", "substituted": "(" + str(safe_floor) + " - " + str(total_stop_distance) + ") / " + str(safe_floor), "value": safety_margin, "unit": "1"})

    status = "safe"
    idx = 0
    if seismic_ratio >= 0.20 or total_stop_distance > 1.5 * safe_floor:
        status = "critical"
        idx = 2
    elif seismic_ratio >= 0.10 or total_stop_distance > safe_floor:
        status = "warning"
        idx = 1

    return {
        "outputs": {
            "low_speed": low_speed,
            "seismic_ratio": seismic_ratio,
            "braking_distance": braking_distance,
            "response_distance": response_distance,
            "total_stop_distance": total_stop_distance,
            "stop_time": stop_time,
            "safety_margin": safety_margin
        },
        "steps": steps,
        "status": status,
        "triggered_threshold_index": idx
    }

if __name__ == '__main__':
    import json
    print(json.dumps(calculate({'rated_speed': 1.6, 'seismic_accel': 0.5, 'decel_rate': 0.6, 'speed_ratio': 0.25, 'speed_cap': 0.63, 'floor_height': 3, 'response_delay': 0.5, 'leveling_time': 1}, {'rated_speed': 'm/s', 'seismic_accel': 'm/s2', 'decel_rate': 'm/s2', 'speed_ratio': 'empty', 'speed_cap': 'm/s', 'floor_height': 'm', 'response_delay': 's', 'leveling_time': 's'}), ensure_ascii=False, indent=2))
