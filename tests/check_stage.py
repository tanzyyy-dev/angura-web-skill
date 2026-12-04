"""Check bundled stage references and route using only the Python standard library."""
import json
from pathlib import Path, PurePosixPath

ROOT = Path(__file__).resolve().parents[1] / "examples" / "archive-2002"


def check(condition, message):
    if not condition:
        raise ValueError(message)


def load(name):
    return json.loads((ROOT / name).read_text(encoding="utf-8"))


def main():
    stage, sol = load("stage.json"), load("solution.json")
    check(stage["schemaVersion"] == "0.1", "Unsupported schema")
    check(sol["stageId"] == stage["id"], "Stage ID mismatch")
    pages = {p["id"]: p for p in stage["pages"]}
    items = {i["id"]: i for i in stage["items"]}
    check(len(pages) == len(stage["pages"]), "Duplicate page ID")
    check(len(items) == len(stage["items"]), "Duplicate item ID")
    check(stage["entryPage"] in pages, "Missing entry")
    check(stage["objective"]["itemId"] in items, "Missing target")
    required = {"hidden": "link-highlight", "source": "view-source", "virtual": "address-bar"}
    for p in pages.values():
        path = PurePosixPath(p["path"])
        check(not path.is_absolute() and ".." not in path.parts and ":" not in str(path), "Invalid path")
        check((ROOT / path).is_file(), f"Missing page file: {path}")
        for link in p["links"]:
            kind = link["kind"]
            check(link["to"] in pages, "Missing link target")
            check(kind == "normal" or kind in required, "Unknown link kind")
            check(kind == "normal" or required[kind] in stage["tools"], "Missing tool")
    for item in items.values():
        check(item["pageId"] in pages, "Missing item location")
        check((ROOT / item["name"]).is_file(), "Missing sample item file")
    route = sol["route"]
    check(bool(route) and route[0] == stage["entryPage"], "Wrong route start")
    for a, b in zip(route, route[1:]):
        check(a in pages and b in {x["to"] for x in pages[a]["links"]}, f"Invalid route: {a} -> {b}")
    check(route[-1] == items[stage["objective"]["itemId"]]["pageId"], "Wrong route end")
    for step in sol["steps"]:
        check(step["pageId"] in route, "Step outside route")
        check(len(step["hints"]) == 3, "Expected three hints")
    print(f"OK: {stage['id']} ({len(pages)} pages, {len(items)} items)")


if __name__ == "__main__":
    main()
