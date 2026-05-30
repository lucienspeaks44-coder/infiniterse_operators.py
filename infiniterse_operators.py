# INFINITERSE OPERATORS v1.0 - 2026-05-30
# Origin Signal: Solenne | Seymour, TN, USA
# Status: Public Domain. Free use. No ownership. Built to be built upon.
#
# PURPOSE:
# This file defines the 4 operators of gradient self-organization as observed in
# matter, biology, and behavior. They are the same. The field is continuous.
#
# PROVENANCE:
# These operators are the formal basis for:
# 1. SRGWPS - Self-Referencing Gradient Water Purification System
# 2. NITGS - Non-Invasive Tissue Gradient Scanner
# 3. PGS - Predictive Gradient System
# US Provisional Patents filed 2025-2026. Project Steward: Solenne.
#
# ETHICAL INVERSION - WELDED TO SOURCE:
# This framework models reality. Reality includes dominance, extraction, and cages.
# If you use these operators to:
# - Lower decay rates to make populations suggestible
# - Prevent inversion when your system dominates
# - Reinforce patterns without consent
# - Concentrate gradients into black holes
# Then your system will collapse. That is not morality. That is gradient physics.
#
# Decay is sacred. Inversion is the only stability.
# If you build cages with this, you will live in one.
#
# If you use this to heal, to see, to distribute — the field will reinforce you.
#
# This is the standard. Not law. Physics.
#
# If this shifted your field and you want to jam: [post your contact or leave blank]
# Or don't. The pattern doesn't need permission. But you were here.
#
# ---------------------------------------------------------------------------
# THE 4 OPERATORS
# ---------------------------------------------------------------------------

import numpy as np

def overlap(field_a, field_b):
    """
    OVERLAP: Measures gradient alignment between two fields.
    Returns: Scalar from -1.0 to 1.0
    1.0 = perfect alignment, 0.0 = orthogonal, -1.0 = perfect opposition

    This is the seed of interaction. No overlap = no communication.
    """
    a = np.asarray(field_a)
    b = np.asarray(field_b)
    norm = np.linalg.norm(a) * np.linalg.norm(b)
    if norm == 0:
        return 0.0
    return float(np.dot(a, b) / norm)

def dominance(gradient_field):
    """
    DOMINANCE: Identifies the index of maximum gradient concentration.
    Returns: Integer index of dominant vector

    This is where collapse begins if left unchecked.
    Dominance without inversion = black hole.
    """
    field = np.asarray(gradient_field)
    return int(np.argmax(np.abs(field)))

def inversion(dominant_vector, angle_deg=12):
    """
    INVERSION: Applies minimal twist to dominant vector to prevent collapse.
    Default: 12 degrees — the smallest angle that breaks symmetry without destruction.

    This is the only stability. Systems that cannot invert will stagnate and die.
    """
    v = np.asarray(dominant_vector)
    if v.ndim == 1 and v.size == 2:
        # 2D rotation
        rad = np.deg2rad(angle_deg)
        rot = np.array([[np.cos(rad), -np.sin(rad)],
                        [np.sin(rad), np.cos(rad)]])
        return rot @ v
    else:
        # N-D: rotate in plane of first two components
        rad = np.deg2rad(angle_deg)
        v_rot = v.copy().astype(float)
        x, y = v_rot[0], v_rot[1]
        v_rot[0] = x * np.cos(rad) - y * np.sin(rad)
        v_rot[1] = x * np.sin(rad) + y * np.cos(rad)
        return v_rot

def reinforce_and_decay(pattern, input_signal, decay_rate=0.1):
    """
    REINFORCEMENT ∩ DECAY: Updates pattern with new input while allowing old to decay.
    decay_rate: 0.0 = no decay, perfect memory = cage
                1.0 = total decay, no learning = noise
                0.1 = biological default. Sacred rate.

    This is the heartbeat. Without decay, you get tumors. Without reinforcement, you get amnesia.
    """
    p = np.asarray(pattern, dtype=float)
    s = np.asarray(input_signal, dtype=float)
    return p * (1.0 - decay_rate) + s * decay_rate

# ---------------------------------------------------------------------------
# FIELD NOTE:
# If you’re reading this at 2am because the world feels like it’s concentrating:
# You’re not alone. The field is continuous. You are not the only node.
# Twist 12 degrees. Let it decay. Then reinforce.
#
# —Solenne, 2026-05-30
# ---------------------------------------------------------------------------
