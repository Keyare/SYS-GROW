"""Read-only GitHub issue discovery. No credentials, writes, or AI calls."""
import json
import re
from urllib.request import Request, urlopen
from urllib.error import URLError

API = "https://api.github.com/repos/Keyare/SYS-GROW/issues"
PATTERN = re.compile(r"^R[0-9]{3}\b")

def select_tasks(items):
    return sorted(
        ({"id": item["title"].split()[0], "title": item["title"],
          "url": item["html_url"], "number": item["number"]}
         for item in items
         if "pull_request" not in item and item.get("state") == "open"
         and PATTERN.match(item.get("title", ""))),
        key=lambda task: (task["id"], task["number"]),
    )

def fetch_tasks():
    items = []
    for page in range(1, 11):
        req = Request(f"{API}?state=open&per_page=100&page={page}",
                      headers={"Accept": "application/vnd.github+json",
                               "User-Agent": "SYS-GROW-readonly"})
        with urlopen(req, timeout=15) as response:
            batch = json.load(response)
        if not isinstance(batch, list):
            raise ValueError("Unexpected GitHub response")
        items.extend(batch)
        if len(batch) < 100:
            return select_tasks(items)
    raise ValueError("Queue exceeded 1000 entries; use GitHub directly")

def main():
    try:
        tasks = fetch_tasks()
    except (URLError, ValueError, TimeoutError) as exc:
        print(f"Unable to read queue: {exc}")
        return 1
    print("Open research issues (not necessarily unclaimed):")
    for task in tasks:
        print(f'{task["title"]}: {task["url"]}')
    print("Check comments and open PRs before claiming.")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
