#!/usr/bin/env python3
from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any


ADVANCED_STEP_KINDS = {
    "arcprojectile",
    "arcprojectilebarrage",
    "beam",
    "emitparticles",
    "fallingsprites",
    "featuregate",
    "orbitsprites",
    "projectilebarrage",
    "projectileflock",
    "risingparticles",
    "scaleactor",
    "screentint",
    "shadereffect",
    "shakecamera",
    "showspriteframe",
    "sparkleburst",
    "tintactor",
    "trail",
    "zoomcamera",
}


TACTICAL_EFFECT_KINDS = {
    "applytoken",
    "cleartoken",
    "cleartokensbytag",
    "heal",
    "modifyaccuracy",
    "modifyactionstat",
    "modifycriticalstage",
    "modifydamage",
    "modifystatstage",
    "preservehealthfloor",
    "sethitcount",
}


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate Suppa Creatures combat content depth.")
    parser.add_argument("pack", nargs="?", default="suppa-creatures/pack.json", type=Path)
    args = parser.parse_args()

    pack = json.loads(args.pack.read_text())
    ruleset = pack["ruleset"]
    presentation = pack["presentation"]
    techniques = ruleset.get("techniques", [])
    tokens = ruleset.get("tokens", [])
    combatants = ruleset.get("combatants", [])
    animations = {animation["id"]: animation for animation in presentation.get("animations", [])}

    failures: list[str] = []
    technique_ids = [technique["id"] for technique in techniques]

    if len(techniques) < 32:
        failures.append(f"expected at least 32 techniques, found {len(techniques)}")

    if len(tokens) < 6:
        failures.append(f"expected at least 6 tactical tokens, found {len(tokens)}")

    if not any(token.get("scope", "").lower() == "side" for token in tokens):
        failures.append("expected at least one side-scoped tactical token")

    techniques_with_effects = [
        technique
        for technique in techniques
        if technique.get("effects")
    ]
    if len(techniques_with_effects) < 20:
        failures.append(f"expected at least 20 techniques with effects, found {len(techniques_with_effects)}")

    tactical_techniques = [
        technique
        for technique in techniques
        if any(
            str(effect.get("kind", "")).lower() in TACTICAL_EFFECT_KINDS
            for effect in technique.get("effects", [])
        )
    ]
    if len(tactical_techniques) < 20:
        failures.append(f"expected at least 20 techniques with tactical effects, found {len(tactical_techniques)}")

    utility_techniques = [
        technique
        for technique in techniques
        if technique.get("power", 0) == 0 or str(technique.get("categoryId", "")).lower() == "utility"
    ]
    if len(utility_techniques) < 8:
        failures.append(f"expected at least 8 utility/setup techniques, found {len(utility_techniques)}")

    missing_animations = [technique_id for technique_id in technique_ids if technique_id not in animations]
    if missing_animations:
        failures.append(f"missing technique animations: {', '.join(missing_animations)}")

    short_animations: list[str] = []
    repetitive_animations: list[str] = []
    advanced_animations = 0
    for technique_id in technique_ids:
        animation = animations.get(technique_id)
        if animation is None:
            continue

        flat_steps = list(flatten_steps(animation["root"]))
        leaf_kinds = {kind(step) for step in flat_steps if kind(step) not in {"sequence", "parallel"}}
        if len(flat_steps) < 10:
            short_animations.append(f"{technique_id}({len(flat_steps)})")
        if len(leaf_kinds) < 5:
            repetitive_animations.append(f"{technique_id}({len(leaf_kinds)} kinds)")
        if any(kind(step) in ADVANCED_STEP_KINDS for step in flat_steps):
            advanced_animations += 1

    if short_animations:
        failures.append(f"animations with fewer than 10 flattened steps: {', '.join(short_animations)}")

    if repetitive_animations:
        failures.append(f"animations with fewer than 5 distinct leaf step kinds: {', '.join(repetitive_animations)}")

    if advanced_animations < 24:
        failures.append(f"expected at least 24 animations with advanced choreography steps, found {advanced_animations}")

    for combatant in combatants:
        active = combatant.get("techniqueIds", [])
        pool = combatant.get("techniquePoolIds", active)
        if len(active) < 4:
            failures.append(f"{combatant['id']} has fewer than 4 active techniques")
        if len(pool) < 7:
            failures.append(f"{combatant['id']} has fewer than 7 pool techniques")
        unknown = sorted(set(active + pool) - set(technique_ids))
        if unknown:
            failures.append(f"{combatant['id']} references unknown techniques: {', '.join(unknown)}")

    if failures:
        for failure in failures:
            print(f"ERROR: {failure}")
        return 1

    print(
        "combat content ok: "
        f"{len(techniques)} techniques, "
        f"{len(tokens)} tokens, "
        f"{len(tactical_techniques)} tactical techniques, "
        f"{advanced_animations} advanced animations"
    )
    return 0


def flatten_steps(step: dict[str, Any]) -> list[dict[str, Any]]:
    steps = [step]
    if kind(step) in {"sequence", "parallel"}:
        for child in step.get("steps", []):
            steps.extend(flatten_steps(child))
    elif kind(step) == "featuregate":
        steps.extend(flatten_steps(step["step"]))
        if step.get("fallback"):
            steps.extend(flatten_steps(step["fallback"]))
    elif kind(step) == "repeat":
        steps.extend(flatten_steps(step["step"]))
    return steps


def kind(step: dict[str, Any]) -> str:
    return str(step.get("kind", "")).lower()


if __name__ == "__main__":
    raise SystemExit(main())
