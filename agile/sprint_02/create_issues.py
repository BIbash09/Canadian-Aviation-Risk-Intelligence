"""Create the Sprint 2 milestones, labels and issues on GitHub.

Uses the GitHub CLI (https://cli.github.com), signed in as the repository owner.

    python agile/sprint_02/create_issues.py            preview only; changes nothing
    python agile/sprint_02/create_issues.py --create   create what is missing

Optional: --project "Group 5 capstone board" also adds the Sprint 2 issues to that
GitHub Project (run `gh auth refresh -s project` once before using it).

The tasks come from issues.json next to this file. An issue whose planning ID, for
example [W6-01], is already in an issue title is skipped, so a second run never
creates duplicates.
"""

import argparse
import json
import re
import shutil
import subprocess
import sys
from datetime import date
from pathlib import Path

TASK_FILE = Path(__file__).resolve().with_name("issues.json")
PLAN_ID = re.compile(r"^\[(W\d+-\d+)\]")
WEEKDAYS = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
MONTHS = ["January", "February", "March", "April", "May", "June", "July",
          "August", "September", "October", "November", "December"]


def gh(*args, stdin=None):
    """Run one GitHub CLI command and return its output; raise on any error."""
    result = subprocess.run(["gh", *args], input=stdin, capture_output=True,
                            text=True, encoding="utf-8")
    if result.returncode != 0:
        raise RuntimeError(f"gh {' '.join(args[:2])}: {result.stderr.strip()}")
    return result.stdout.strip()


def gh_json(*args):
    return json.loads(gh(*args) or "null")


def long_date(iso):
    d = date.fromisoformat(iso)
    return f"{WEEKDAYS[d.weekday()]}, {MONTHS[d.month - 1]} {d.day}, {d.year}"


def short_date(iso):
    d = date.fromisoformat(iso)
    return f"{WEEKDAYS[d.weekday()][:3]} {MONTHS[d.month - 1][:3]} {d.day}"


def issue_title(task):
    return f"[{task['id']}] {task['title']}"


def issue_body(task):
    lines = [
        "## Purpose", "",
        task["purpose"], "",
        f"**Owner:** {task['owner']} · **Reviewer:** {task['reviewer']} · **Covers:** {task['covers']}", "",
        "## Deliverable", "",
        *[f"- {item}" for item in task["deliverable"]], "",
        "## Acceptance criteria", "",
        *[f"- [ ] {item}" for item in task["acceptance"]], "",
        "## Timing and evidence", "",
        f"Sprint 2, milestone {task['milestone']}. Due {long_date(task['due'])}. "
        f"Depends on: {task['depends_on']}. Planning ID {task['id']} in `agile/sprint_02/plan.md`. "
        "Link the pull request that closes this issue and the reviewer's approval.",
    ]
    return "\n".join(lines) + "\n"


def check_plan(plan):
    """Stop before touching GitHub if the task file is inconsistent."""
    milestones = {m["title"] for m in plan["milestones"]}
    labels = {label["name"] for label in plan["labels"]} | {"documentation"}
    ids = [task["id"] for task in plan["issues"]]
    problems = [f"duplicate planning ID {i}" for i in sorted(set(ids)) if ids.count(i) > 1]
    for task in plan["issues"]:
        if not PLAN_ID.match(issue_title(task)):
            problems.append(f"{task['id']}: planning ID must look like W6-01")
        if task["milestone"] not in milestones:
            problems.append(f"{task['id']}: unknown milestone {task['milestone']}")
        for name in (task["owner"], task["reviewer"]):
            if name not in plan["people"]:
                problems.append(f"{task['id']}: unknown person {name}")
        for label in task["labels"]:
            if label not in labels:
                problems.append(f"{task['id']}: unknown label {label}")
        date.fromisoformat(task["due"])
    if problems:
        sys.exit("issues.json has problems, nothing was changed:\n  " + "\n  ".join(problems))


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    parser = argparse.ArgumentParser(description="Create the Sprint 2 milestones, labels and issues.")
    parser.add_argument("--create", action="store_true",
                        help="create what is missing (without it, the script only shows a preview)")
    parser.add_argument("--project", metavar="TITLE",
                        help="also add the Sprint 2 issues to this GitHub Project")
    args = parser.parse_args()

    plan = json.loads(TASK_FILE.read_text(encoding="utf-8"))
    check_plan(plan)
    repo, people = plan["repository"], plan["people"]
    owner = repo.split("/")[0]

    if shutil.which("gh") is None:
        sys.exit("GitHub CLI not found. Install it (brew install gh, or conda install -c conda-forge gh), "
                 "then run: gh auth login")
    try:
        login = gh("api", "user", "--jq", ".login")
    except RuntimeError:
        sys.exit("Not signed in to GitHub. Run: gh auth login")
    if login.lower() != owner.lower():
        sys.exit(f"Signed in as {login}. Sign in as {owner} (gh auth login) so the repository owner "
                 "creates the issues. Nothing was changed.")

    have_milestones = {m["title"]: m for m in gh_json("api", f"repos/{repo}/milestones?state=all&per_page=100")}
    have_labels = {label["name"].lower() for label in
                   gh_json("label", "list", "--repo", repo, "--limit", "200", "--json", "name")}
    have_issues = {}
    for issue in gh_json("issue", "list", "--repo", repo, "--state", "all", "--limit", "1000",
                         "--json", "number,title"):
        match = PLAN_ID.match(issue["title"])
        if match:
            have_issues[match.group(1)] = issue["number"]

    new_milestones = [m for m in plan["milestones"] if m["title"] not in have_milestones]
    new_labels = [label for label in plan["labels"] if label["name"].lower() not in have_labels]
    new_issues = [task for task in plan["issues"] if task["id"] not in have_issues]
    skipped = [task for task in plan["issues"] if task["id"] in have_issues]
    moves = []
    for item in plan["existing_issues"]:
        current = gh_json("issue", "view", str(item["number"]), "--repo", repo, "--json", "milestone")
        title = (current.get("milestone") or {}).get("title")
        if title != item["milestone"]:
            moves.append((item["number"], title, item["milestone"]))

    print(f"Repository {repo}, signed in as {login}\n")
    print(f"Milestones to create ({len(new_milestones)}):")
    for m in new_milestones:
        print(f"  {m['title']}  due {short_date(m['due'])}")
    print(f"\nLabels to create ({len(new_labels)}): " + (", ".join(l["name"] for l in new_labels) or "none"))
    print(f"\nIssues to create ({len(new_issues)}):")
    for task in new_issues:
        print(f"  {issue_title(task)}\n      assigned to {people[task['owner']]}, reviewer {task['reviewer']}, "
              f"{task['milestone']}, due {short_date(task['due'])}, labels {', '.join(task['labels'])}")
    if skipped:
        print(f"\nAlready on GitHub, skipped ({len(skipped)}): "
              + ", ".join(f"{t['id']} (#{have_issues[t['id']]})" for t in skipped))
    for number, old, new in moves:
        print(f"\nIssue #{number}: milestone {old or 'none'} -> {new}")

    if not args.create:
        print("\nPreview only: nothing was changed. To create these, run the same command with --create.")
        return

    created = []
    try:
        for m in new_milestones:
            gh("api", f"repos/{repo}/milestones", "-f", f"title={m['title']}",
               "-f", f"due_on={m['due']}T12:00:00Z", "-f", f"description={m['description']}")
            print(f"Created milestone {m['title']}")
        for label in new_labels:
            gh("label", "create", label["name"], "--repo", repo, "--color", label["color"],
               "--description", label["description"])
            print(f"Created label {label['name']}")
        for task in new_issues:
            url = gh("issue", "create", "--repo", repo, "--title", issue_title(task),
                     "--body-file", "-", "--assignee", people[task["owner"]],
                     "--milestone", task["milestone"], "--label", ",".join(task["labels"]),
                     stdin=issue_body(task))
            created.append(url)
            print(f"Created {url}  {issue_title(task)}")
        for number, _, new in moves:
            gh("issue", "edit", str(number), "--repo", repo, "--milestone", new)
            print(f"Issue #{number} moved to {new}")
    except RuntimeError as error:
        sys.exit(f"\nStopped: {error}\nRun the same command again; anything already created is skipped.")

    if args.project:
        targets = [f"https://github.com/{repo}/issues/{have_issues[t['id']]}" for t in skipped] + created
        try:
            for url in targets:
                gh("issue", "edit", url, "--add-project", args.project)
            print(f"\nAdded {len(targets)} issues to the project {args.project}.")
        except RuntimeError as error:
            print(f"\nThe issues exist, but adding them to the project failed: {error}\n"
                  "Run `gh auth refresh -s project`, then run this command again with --create --project.")

    print(f"\nDone: {len(created)} issues created.")


if __name__ == "__main__":
    main()
