"""Count distinct worker returns grouped by objective, using host worker IDs."""

import argparse

GROUPS = 10


def tally(size, checked, pending):
    """Each list represents one group. Pending groups still need reconciliation."""
    if size < 2:
        raise ValueError("A swarm needs at least two workers.")
    if len(checked) + len(pending) > GROUPS:
        raise ValueError("Expected at most ten groups.")
    seen = set()
    for group in checked + pending:
        if not group or len(group) > size:
            raise ValueError("List one returned worker per filled slot in a group.")
        for worker in group:
            if not worker.strip() or worker in seen:
                raise ValueError("Use a unique, nonempty host ID for each worker.")
            seen.add(worker)
    complete = sum(len(group) == size for group in checked)
    status = "10× swarm complete" if complete == GROUPS else "10× swarm incomplete"
    return f"{complete}/{GROUPS} groups · {len(seen)}/{GROUPS * size} workers delivered · {status}"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("size", type=int, help="Workers in one ordinary swarm")
    parser.add_argument("--checked", nargs="+", action="append", default=[], metavar="ID",
                        help="Returned workers in one group whose findings were checked together")
    parser.add_argument("--pending", nargs="+", action="append", default=[], metavar="ID",
                        help="Returned workers in one group still awaiting review")
    args = parser.parse_args()
    try:
        print(tally(args.size, args.checked, args.pending))
    except ValueError as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()
