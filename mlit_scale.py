#!/usr/bin/env python3
"""Calculate exact scale dimensions and FDM pause layers for 330x165mm Japanese MLIT plates."""
import json, math, sys

def scale_plate(denom: int = 24, layer_h: float = 0.12, base_mm: float = 0.8, emboss_mm: float = 0.36) -> dict:
    w = round(330.0 / denom, 2)
    h = round(165.0 / denom, 2)
    bolt_pitch = round(210.0 / denom, 2)
    pause_layer = math.ceil(base_mm / layer_h) + 1
    total_layers = math.ceil((base_mm + emboss_mm) / layer_h)
    return {"scale": f"1/{denom}", "width_mm": w, "height_mm": h, "m6_bolt_pitch_mm": bolt_pitch, "filament_swap_layer": pause_layer, "total_layers": total_layers}

if __name__ == "__main__":
    d = int(sys.argv[1]) if len(sys.argv) > 1 else 24
    print(json.dumps(scale_plate(d), indent=2))
