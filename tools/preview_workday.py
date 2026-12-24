"""Compare a Jobs API sample page on stdin with the Workday registry, read-only."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from intern_engine import discover, registry  # noqa: E402


def candidates(jobs):
    listings = [
        {"company_name": job["organization"], "url": job["url"]}
        for job in jobs
        if job["source"] == "workday" and job["source_type"] == "ats"
    ]
    names = discover._listing_names(listings)
    urls = "\n".join(item["url"] for item in listings)
    boards = {}
    for item in discover._extract_workday(urls, names).values():
        board = registry.validate_company({
            "name": item["name"], "slug": item["tenant"], "ats": "workday",
            "wd": item["wd"], "site": item["site"],
            **({"host": item["host"]} if item.get("host") else {}),
        })
        boards.setdefault(registry.board_key(board), board)
    return boards


if __name__ == "__main__":
    known = {registry.board_key(board) for board in registry.load()}
    boards = candidates(json.load(sys.stdin)["jobs"])
    for key, board in boards.items():
        if key not in known:
            print(json.dumps(board))
    print(f"{len(boards)} boards, {len(boards.keys() - known)} new candidates", file=sys.stderr)
