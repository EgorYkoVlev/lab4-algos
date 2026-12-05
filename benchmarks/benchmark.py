from collections.abc import Callable, Iterator
from time import perf_counter
from multiprocessing import Process, Pipe
from multiprocessing.connection import Connection

from .models import BenchmarkResults
from algorithms.errors import InvalidArgumentValueError
from algorithms.sorting import bubble_sort, merge_sort
from algorithms.generators import (
    generate_random,
    generate_sorted,
    generate_reversed,
    generate_almost_sorted,
    generate_duplicates,
)

SIZES = [100_000, 1_000_000, 10_000_000]
SIZES_FOR_BUBBLE_SORT = [100, 1_000, 10_000]

REPEATS = 5
SEED = 42

TIMEOUT = 25
MERGE_TIMEOUT = 200

SORTING_ALGORITHMS = {
    "bubble_sort": bubble_sort,
    "merge_sort": merge_sort,
}
GENERATORS = {
    "random": generate_random,
    "sorted": generate_sorted,
    "reversed": generate_reversed,
    "almost_sorted": generate_almost_sorted,
    "duplicates": generate_duplicates,
}


def _sorting_worker(
    sort_func: Callable[[list[int]], list[int]],
    data: list[int],
    connection: Connection,
) -> None:
    try:
        data_copy = data.copy()
        connection.send(("ready", None))
        start = perf_counter()
        tmp_result = sort_func(data_copy)
        end = perf_counter()
        del tmp_result
        difference = end - start
        connection.send(("ok", difference))
    except Exception as error:
        connection.send(("error", repr(error)))
    finally:
        connection.close()


def _measure_with_timeout(
    sort_func: Callable[[list[int]], list[int]],
    data: list[int],
    timeout: float = TIMEOUT,
    startup_timeout: float = 120,
) -> tuple[str, float | str | None]:
    if timeout <= 0 or startup_timeout <= 0:
        raise InvalidArgumentValueError("тайм-аут должен быть положительным")

    receive_conn, send_conn = Pipe(duplex=False)
    process = Process(target=_sorting_worker, args=(sort_func, data, send_conn))
    try:
        process.start()
        send_conn.close()
        if not receive_conn.poll(startup_timeout):
            return "startup_timeout", None
        status, value = receive_conn.recv()
        if status != "ready":
            return "error", str(value)
        if not receive_conn.poll(timeout):
            return "timeout", None
        status, value = receive_conn.recv()
        if status != "ok":
            return "error", str(value)
        return status, value
    except (EOFError, OSError) as error:
        return "error", str(error)
    finally:
        if process.pid is not None:
            if process.is_alive():
                process.terminate()

            process.join()
            process.close()

        receive_conn.close()
        send_conn.close()


def _run_experiment(
    algorithm: str,
    dataset: str,
    data: list[int],
    seed: int = SEED,
    repeats: int = REPEATS,
    timeout: float = TIMEOUT,
) -> BenchmarkResults:
    if repeats <= 0:
        raise InvalidArgumentValueError(
            "кол-во повторов должно быть натуральным числом"
        )

    result = BenchmarkResults(
        algorithm=algorithm,
        dataset=dataset,
        size=len(data),
        seed=seed,
        repeats_requested=repeats,
        timeout=timeout,
    )

    sort_func = SORTING_ALGORITHMS[algorithm]

    for _ in range(repeats):
        status, value = _measure_with_timeout(sort_func, data, timeout=timeout)
        if status == "ok" and isinstance(value, float):
            result.times.append(value)
        else:
            result.status = status if status != "ok" else "error"
            result.error = str(value) if value is not None else None
            break
    return result


def run_benchmark(
    sizes: list[int] | None = None,
    seed: int = SEED,
    repeats: int = REPEATS,
) -> Iterator[BenchmarkResults]:
    if sizes is None:
        sizes = SIZES_FOR_BUBBLE_SORT + SIZES

    for size in sizes:
        for dataset_name, generator in GENERATORS.items():
            data = generator(size, seed=seed)
            for algorithm_name in SORTING_ALGORITHMS:
                timeout = MERGE_TIMEOUT if algorithm_name == "merge_sort" else TIMEOUT
                result = _run_experiment(
                    algorithm=algorithm_name,
                    dataset=dataset_name,
                    data=data,
                    seed=seed,
                    repeats=repeats,
                    timeout=timeout,
                )
                yield result
            del data
