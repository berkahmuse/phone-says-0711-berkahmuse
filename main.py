#!/usr/bin/env python3
"""A phone finally testifies about the morning alarm negotiations."""

import os
from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class SnoozeLedger:
    alarms_set: str
    snoozes: str
    excuse: str
    interval: str

    def testimony(self) -> str:
        opening = (
            f"You set {self.alarms_set} alarms, snoozed me "
            f"{self.snoozes} times, then told your boss {self.excuse}."
        )
        rebuttal = "I did."
        verdict = (
            "You negotiated with me like a hostage-taker, "
            f"{self.interval} at a time."
        )
        return " ".join((opening, rebuttal, verdict))


def main() -> None:
    ledger = SnoozeLedger(
        alarms_set="five",
        snoozes="nine",
        excuse="I never went off",
        interval="seven minutes",
    )
    line = ledger.testimony()
    assert "\n" not in line and "\r" not in line
    assert 1 <= len(line) <= 200
    assert line.strip()
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(line + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
