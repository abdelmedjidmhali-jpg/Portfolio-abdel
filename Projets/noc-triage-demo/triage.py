#!/usr/bin/env python3
"""Démonstration pédagogique de qualification d'alarmes NOC, sur données fictives."""

import argparse
import csv
import json
from datetime import datetime
from pathlib import Path

REQUIRED = {"timestamp", "alarm_id", "equipment", "service", "severity", "state"}
RANK = {"CRITICAL": 0, "MAJOR": 1, "MINOR": 2}
STATES = {"ACTIVE", "CLEARED"}


def load_alarms(path: Path) -> list[dict]:
    with path.open(newline="", encoding="utf-8") as stream:
        reader = csv.DictReader(stream)
        if not reader.fieldnames or not REQUIRED.issubset(reader.fieldnames):
            raise ValueError(f"Colonnes requises : {', '.join(sorted(REQUIRED))}")
        latest = {}
        for line, row in enumerate(reader, 2):
            try:
                row["severity"] = row["severity"].strip().upper()
                row["state"] = row["state"].strip().upper()
                row["time"] = datetime.fromisoformat(row["timestamp"].strip())
                if row["severity"] not in RANK or row["state"] not in STATES:
                    raise ValueError("gravité ou état inconnu")
                if not all(row[key].strip() for key in ("alarm_id", "equipment", "service")):
                    raise ValueError("champ obligatoire vide")
            except ValueError as exc:
                raise ValueError(f"Ligne {line} : {exc}") from exc
            previous = latest.get(row["alarm_id"])
            if previous is None or row["time"] >= previous["time"]:
                latest[row["alarm_id"]] = row
    return [alarm for alarm in latest.values() if alarm["state"] == "ACTIVE"]


def summarize(alarms: list[dict]) -> list[dict]:
    """Regroupe les alarmes actives par service et équipement."""
    groups = {}
    for alarm in alarms:
        key = (alarm["service"].strip(), alarm["equipment"].strip())
        group = groups.setdefault(key, {"service": key[0], "equipment": key[1],
                                        "severity": alarm["severity"], "alarm_ids": []})
        group["alarm_ids"].append(alarm["alarm_id"])
        if RANK[alarm["severity"]] < RANK[group["severity"]]:
            group["severity"] = alarm["severity"]
    return sorted(groups.values(), key=lambda item: (
        RANK[item["severity"]], item["service"], item["equipment"]))


def main() -> None:
    parser = argparse.ArgumentParser(description="Synthèse d'alarmes fictives pour un exercice NOC")
    parser.add_argument("csv_file", type=Path)
    args = parser.parse_args()
    print(json.dumps(summarize(load_alarms(args.csv_file)), ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
