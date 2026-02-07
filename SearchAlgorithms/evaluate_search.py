import argparse
import csv
import datetime as dt
import os
import random
import re
import time
from multiprocessing import Process, Queue
from pathlib import Path

DEFAULT_SEEDS = [0] # [0, 1, 2, 3, 4]
DEFAULT_RUNS = 1 # 5
DEFAULT_TIMEOUT_SEC = 5.0 # 30.0

ALGORITHM_NAMES = [
    "bfs_tree",
    "bfs_graph",
    "dfs_tree",
    "dfs_graph",
]

FILENAME_RE = re.compile(r"maze\d+_dim(\d+)\.txt$")


def parse_dim_from_filename(path: Path):
    match = FILENAME_RE.search(path.name)
    if not match:
        return None
    return int(match.group(1))


def collect_mazes(dataset_root: Path, maze_type: str):
    maze_dir = dataset_root / maze_type
    if not maze_dir.exists():
        raise FileNotFoundError(f"Maze directory not found: {maze_dir}")
    files = sorted(maze_dir.glob("*.txt"))
    items = []
    for file in files:
        dim = parse_dim_from_filename(file)
        items.append((file, dim))
    items.sort(key=lambda x: (x[1] is None, x[1], x[0].name))
    return items


def pick_increasing_sizes(items, rng: random.Random, count: int):
    if len(items) == 0:
        return []
    if len(items) <= count:
        return items

    sorted_items = items[:]
    bins = []
    total = len(sorted_items)
    for i in range(count):
        start = int(i * total / count)
        end = int((i + 1) * total / count)
        if end <= start:
            end = min(start + 1, total)
        bins.append(sorted_items[start:end])

    picks = []
    for bin_items in bins:
        if not bin_items:
            continue
        picks.append(rng.choice(bin_items))

    if len(picks) < count:
        # Fallback: evenly spaced picks
        step = max(total // count, 1)
        picks = [sorted_items[i] for i in range(0, total, step)][:count]

    picks.sort(key=lambda x: (x[1] is None, x[1], x[0].name))
    return picks


def run_search_worker(maze_path, algorithm_name, result_queue):
    import numpy as np
    import tracemalloc
    from maze_utils import MazeProblem
    from algorithms import bfs_tree, bfs_graph, dfs_tree, dfs_graph

    algo_map = {
        "bfs_tree": bfs_tree,
        "bfs_graph": bfs_graph,
        "dfs_tree": dfs_tree,
        "dfs_graph": dfs_graph,
    }

    maze = np.loadtxt(maze_path, dtype=int)
    problem = MazeProblem(
        maze,
        initial_state=(1, 0),
        goal_state=(maze.shape[0] - 2, maze.shape[1] - 1),
    )

    tracemalloc.start()
    start = time.perf_counter()
    status = "ok"
    result = None

    try:
        result = algo_map[algorithm_name](problem)
        if isinstance(result, tuple) and len(result) == 2:
            result, _info = result
    except Exception as exc:
        status = f"error:{type(exc).__name__}"

    end = time.perf_counter()
    current, peak = tracemalloc.get_traced_memory()
    tracemalloc.stop()

    if result in (None, "cutoff", "failure"):
        found = False
        solution_len = None
        path_cost = None
    else:
        found = True
        solution_len = len(result)
        path_cost = solution_len

    result_queue.put(
        {
            "status": status,
            "found": found,
            "time_sec": end - start,
            "path_cost": path_cost,
            "solution_len": solution_len,
            "peak_mem_bytes": peak,
        }
    )


def run_search_with_timeout(maze_path, algorithm_name, timeout_sec):
    queue = Queue()
    process = Process(target=run_search_worker, args=(maze_path, algorithm_name, queue))
    start = time.perf_counter()
    process.start()
    process.join(timeout=timeout_sec)

    if process.is_alive():
        process.terminate()
        process.join()
        return {
            "status": "timeout",
            "found": False,
            "time_sec": time.perf_counter() - start,
            "path_cost": None,
            "solution_len": None,
            "peak_mem_bytes": None,
        }

    if queue.empty():
        return {
            "status": "no_result",
            "found": False,
            "time_sec": time.perf_counter() - start,
            "path_cost": None,
            "solution_len": None,
            "peak_mem_bytes": None,
        }

    return queue.get()


def evaluate(dataset_root: Path, seeds, runs, timeout_sec, output_path: Path):
    perfect_items = collect_mazes(dataset_root, "perfect_maze")
    imperfect_items = collect_mazes(dataset_root, "imperfect_maze")

    output_path.parent.mkdir(parents=True, exist_ok=True)

    with output_path.open("w", newline="") as csvfile:
        writer = csv.DictWriter(
            csvfile,
            fieldnames=[
                "seed",
                "maze_type",
                "maze_path",
                "maze_dim",
                "algorithm",
                "variant",
                "run_index",
                "status",
                "found",
                "time_sec",
                "path_cost",
                "solution_len",
                "peak_mem_bytes",
            ],
        )
        writer.writeheader()

        for seed in seeds:
            rng = random.Random(seed)
            perfect_picks = pick_increasing_sizes(perfect_items, rng, count=1) # count=5
            imperfect_picks = pick_increasing_sizes(imperfect_items, rng, count=1) # count=5

            for maze_type, picks in (
                ("perfect", perfect_picks),
                ("imperfect", imperfect_picks),
            ):
                for maze_path, maze_dim in picks:
                    for algorithm_name in ALGORITHM_NAMES:
                        variant = "tree" if algorithm_name.endswith("_tree") else "graph"
                        for run_index in range(1, runs + 1):
                            result = run_search_with_timeout(
                                str(maze_path),
                                algorithm_name,
                                timeout_sec,
                            )
                            # Extract relative path after '2/' - avoids clutter in logs
                            maze_path_str = str(maze_path)
                            if '2/' in maze_path_str:
                                relative_maze_path = maze_path_str.split('2/', 1)[1]
                            else:
                                relative_maze_path = str(maze_path)
                            
                            writer.writerow(
                                {
                                    "seed": seed,
                                    "maze_type": maze_type,
                                    "maze_path": relative_maze_path,
                                    "maze_dim": maze_dim,
                                    "algorithm": algorithm_name,
                                    "variant": variant,
                                    "run_index": run_index,
                                    "status": result["status"],
                                    "found": result["found"],
                                    "time_sec": result["time_sec"],
                                    "path_cost": result["path_cost"],
                                    "solution_len": result["solution_len"],
                                    "peak_mem_bytes": result["peak_mem_bytes"],
                                }
                            )


def parse_args():
    default_root = Path(__file__).resolve().parent / "datasets" / "mexwell" / "maze-dataset" / "versions" / "2"
    timestamp = dt.datetime.now().strftime("%Y%m%d_%H%M%S")
    default_log = Path(__file__).resolve().parent / "eval_logs" / f"eval_log_{timestamp}.csv"

    parser = argparse.ArgumentParser(description="Evaluate BFS/DFS tree/graph on maze datasets.")
    parser.add_argument("--dataset-root", type=str, default=str(default_root))
    parser.add_argument("--seeds", type=int, nargs="*", default=DEFAULT_SEEDS)
    parser.add_argument("--runs", type=int, default=DEFAULT_RUNS)
    parser.add_argument("--timeout-sec", type=float, default=DEFAULT_TIMEOUT_SEC)
    parser.add_argument("--output", type=str, default=str(default_log))
    return parser.parse_args()


def main():
    args = parse_args()
    dataset_root = Path(args.dataset_root)
    output_path = Path(args.output)

    evaluate(
        dataset_root=dataset_root,
        seeds=args.seeds,
        runs=args.runs,
        timeout_sec=args.timeout_sec,
        output_path=output_path,
    )

    print(f"Evaluation complete. Log written to: {output_path}")


if __name__ == "__main__":
    main()
