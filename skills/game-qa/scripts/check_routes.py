"""Check a finite transition graph for unreachable states and stranded players."""
import argparse
from collections import deque
import json
from pathlib import Path


def traverse(edges, roots):
    seen = dict.fromkeys(roots)
    queue = deque(seen)
    while queue:
        state = queue.popleft()
        for other in edges[state]:
            if other not in seen:
                seen[other] = state
                queue.append(other)
    return seen


def check(data):
    if not isinstance(data, dict):
        raise ValueError("expected an object")
    edges = data.get("edges")
    start = data.get("start")
    ends = data.get("ends")
    if not isinstance(edges, dict) or not edges or not all(edges):
        raise ValueError("expected a non-empty adjacency map with named states")
    if not isinstance(start, str) or start not in edges:
        raise ValueError("missing start state")
    reverse = {name: [] for name in edges}
    for state, targets in edges.items():
        if not isinstance(targets, list):
            raise ValueError("each adjacency list must be an array")
        for target in targets:
            if not isinstance(target, str) or target not in edges:
                raise ValueError(f"unknown destination from {state}")
            reverse[target].append(state)
    if not isinstance(ends, list) or not ends or any(
            not isinstance(end, str) or end not in edges for end in ends):
        raise ValueError("expected one or more declared endings")
    seen = traverse(edges, [start])
    finishable = traverse(reverse, ends)
    stranded = [name for name in seen if name not in finishable]
    unreachable = sorted(edges.keys() - seen.keys())
    path = []
    if stranded:
        node = stranded[0]
        while node is not None:
            path.append(node)
            node = seen[node]
    return {"reachable": len(seen), "unreachable": unreachable,
            "stranded": stranded, "first_failure_path": path[::-1]}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("graph", type=Path)
    args = parser.parse_args()
    try:
        result = check(json.loads(args.graph.read_text(encoding="utf-8")))
    except (OSError, ValueError) as error:
        parser.error(str(error))
    print(json.dumps(result, indent=2))
    raise SystemExit(int(bool(result["stranded"] or result["unreachable"])))
