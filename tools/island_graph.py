"""Summarize recorded accepted research connections; not a proof checker."""
import argparse
import json
from pathlib import Path

STATUSES = {"proposed", "accepted", "rejected", "stale"}


def groups(data):
    islands = data["islands"]
    if not isinstance(islands, list) or any(not isinstance(x, str) or not x.strip() for x in islands):
        raise ValueError("islands must be a list of nonempty identifiers")
    if len(set(islands)) != len(islands):
        raise ValueError("duplicate island ID")
    adj = {i: set() for i in islands}
    for edge in data["connections"]:
        a, b, status = edge["a"], edge["b"], edge["status"]
        if a not in adj or b not in adj or a == b or status not in STATUSES:
            raise ValueError("invalid connection")
        if status == "accepted":
            audit = edge.get("audit")
            if not isinstance(audit, str) or not audit.strip():
                raise ValueError("accepted connection requires an audit reference")
            adj[a].add(b)
            adj[b].add(a)
    unseen = set(islands)
    result = []
    while unseen:
        todo = [min(unseen)]
        component = set()
        while todo:
            node = todo.pop()
            if node in unseen:
                unseen.remove(node)
                component.add(node)
                todo.extend(adj[node] & unseen)
        result.append(sorted(component))
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("ledger", type=Path)
    args = parser.parse_args()
    data = json.loads(args.ledger.read_text(encoding="utf-8"))
    print(json.dumps({"accepted_connection_groups": groups(data)}, indent=2))


if __name__ == "__main__":
    main()
