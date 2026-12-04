import csv
from dataclasses import asdict
from pathlib import Path

from .models import BenchmarkResults

FIELDNAMES = [
    "algorithm",
    "dataset",
    "size",
    "seed",
    "repeats_requested",
    "repeats_completed",
    "timeout",
    "median",
    "mean",
    "min",
    "max",
    "times",
    "status",
    "error",
]


def _result_to_dict(result: BenchmarkResults) -> dict:
    dict_result = asdict(result)
    dict_result["repeats_completed"] = result.repeats_completed
    dict_result["median"] = result.median
    dict_result["mean"] = result.mean
    dict_result["min"] = result.min
    dict_result["max"] = result.max
    dict_result["times"] = ";".join(str(time) for time in result.times)
    return dict_result


def initialize_report(path: Path):
    path.parent.mkdir(parents=True, exist_ok=True)

    with path.open("w", newline="", encoding="utf-8-sig") as file:
        writer = csv.DictWriter(file, fieldnames=FIELDNAMES)
        writer.writeheader()


def append_result(path: Path, result: BenchmarkResults) -> None:
    with path.open("a", newline="", encoding="utf-8-sig") as file:
        writer = csv.DictWriter(file, fieldnames=FIELDNAMES)
        writer.writerow(_result_to_dict(result))
