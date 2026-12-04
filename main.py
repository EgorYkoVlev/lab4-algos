import sys
from pathlib import Path

from benchmarks.benchmark import run_benchmark
from benchmarks.report import append_result, initialize_report


def main():
    project_root = Path(__file__).parent
    report_path = project_root / "results" / "benchmark_results.csv"

    initialize_report(report_path)

    for result in run_benchmark():
        append_result(report_path, result)


if __name__ == "__main__":
    sys.exit(main())
