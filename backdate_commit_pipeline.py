#!/usr/bin/env python3
"""Interactive backdated Git commit pipeline.

Repository : Economics-for-Engineers-Quantitative-Analysis
Period     : 2025-08-01 (Day-01) to 2025-08-31 (Day-31), timezone +05:30

What it does
1. Removes a stale .git/index.lock, runs `git init` + `git branch -M main`
   when no repository exists, and makes sure user.name / user.email are set.
2. Asks for the (empty) GitHub repository URL and the minimum / maximum
   number of commits per day.
3. Walks through Day-01 ... Day-31, staging the files of each day
   incrementally across N commits with sorted daytime timestamps (+05:30).
   If a day has more commits than files, a clean revision note is appended
   to that day's README.md so every commit contains a real change.
4. Prints a summary table and optionally pushes everything to origin/main.

Run it from the repository root:  python backdate_commit_pipeline.py
"""
import json
import os
import random
import subprocess
import sys
from datetime import date, datetime, timedelta, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent
TZ = timezone(timedelta(hours=5, minutes=30))
CMD_TIMEOUT = 15            # seconds for every git command except the push
PUSH_TIMEOUT = 180          # a network push may legitimately take longer
START = date(2025, 8, 1)
TOTAL_DAYS = 31
ROOT_FILES = ["README.md", "repo_metadata.json", "requirements.txt",
              "backdate_commit_pipeline.py"]
DAY_FILES = ["README.md", "econ_model.py", "metadata.json"]
REVISION_NOTES = [
    "Reviewed the formulas and units for consistency.",
    "Clarified the interpretation of the numerical results.",
    "Added a reminder to cross-check answers by hand calculation.",
    "Tidied wording in the worked example description.",
    "Noted an extension idea for further practice.",
    "Re-read the code comments for clarity.",
    "Confirmed the exercises match the day's learning goals.",
    "Polished the key takeaways section.",
]


def log(message=""):
    print(message, flush=True)


def git(*args, env=None, timeout=CMD_TIMEOUT, check=True):
    """Run a git command inside the repository with a timeout."""
    full_env = os.environ.copy()
    if env:
        full_env.update(env)
    try:
        result = subprocess.run(["git", *args], cwd=str(ROOT), env=full_env,
                                capture_output=True, text=True, timeout=timeout)
    except subprocess.TimeoutExpired:
        raise RuntimeError(f"`git {' '.join(args)}` timed out after {timeout}s")
    if check and result.returncode != 0:
        detail = (result.stderr or result.stdout).strip()
        raise RuntimeError(f"`git {' '.join(args)}` failed: {detail}")
    return result


def prepare_repository():
    lock = ROOT / ".git" / "index.lock"
    if lock.exists():
        lock.unlink()
        log("Removed stale .git/index.lock")
    if not (ROOT / ".git").exists():
        log("No repository found - running git init")
        git("init")
        if git("branch", "-M", "main", check=False).returncode != 0:
            git("symbolic-ref", "HEAD", "refs/heads/main")
    for key, default in (("user.name", "Economics Student"),
                         ("user.email", "student@example.com")):
        if not git("config", key, check=False).stdout.strip():
            value = input(f"git {key} is not set. Enter a value [{default}]: ").strip()
            git("config", key, value or default)
    log("Git identity: "
        f"{git('config', 'user.name').stdout.strip()} <{git('config', 'user.email').stdout.strip()}>")


def ask_int(prompt, default, minimum=1):
    while True:
        raw = input(f"{prompt} [default {default}]: ").strip()
        if not raw:
            return default
        if raw.isdigit() and int(raw) >= minimum:
            return int(raw)
        log(f"  Please enter a whole number >= {minimum}.")


def configure_remote():
    url = ""
    while not url:
        url = input("Empty GitHub repository URL (e.g. https://github.com/user/repo.git): ").strip()
    remotes = git("remote", check=False).stdout.split()
    if "origin" in remotes:
        git("remote", "set-url", "origin", url)
        log("Updated existing remote 'origin'")
    else:
        git("remote", "add", "origin", url)
        log("Added remote 'origin'")
    return url


def load_day(number):
    folder = ROOT / f"Day-{number:02d}"
    meta = json.loads((folder / "metadata.json").read_text(encoding="utf-8"))
    return folder, meta


def chunk(items, parts):
    """Split items into `parts` consecutive, nearly equal groups."""
    parts = max(1, min(parts, len(items)))
    size, extra = divmod(len(items), parts)
    groups, index = [], 0
    for g in range(parts):
        step = size + (1 if g < extra else 0)
        groups.append(items[index:index + step])
        index += step
    return groups


def daytime_stamps(day, count):
    """Sorted random timestamps between 09:00 and 21:00 (+05:30)."""
    minutes = sorted(random.sample(range(9 * 60, 21 * 60), count))
    return [datetime(day.year, day.month, day.day, m // 60, m % 60,
                     random.randint(0, 59), tzinfo=TZ) for m in minutes]


def append_revision_note(readme, number, counter):
    note = REVISION_NOTES[counter % len(REVISION_NOTES)]
    with readme.open("a", encoding="utf-8") as handle:
        handle.write(f"\n> Revision note {counter + 1} (Day {number:02d}): {note}\n")


def has_staged_changes():
    return git("diff", "--cached", "--quiet", check=False).returncode == 1


def commit_day(number, folder, meta, commits):
    stamps = daytime_stamps(START + timedelta(days=number - 1), commits)
    files = [f"{folder.name}/{name}" for name in DAY_FILES]
    if number == 1:
        files = ROOT_FILES + files
    groups = chunk(files, commits)
    messages = meta["commit_messages"]
    readme = folder / "README.md"
    notes = 0
    for index in range(commits):
        if index < len(groups):
            for path in groups[index]:
                git("add", "--", path)
        if index >= len(groups) or not has_staged_changes():
            append_revision_note(readme, number, notes)
            notes += 1
            git("add", "--", f"{folder.name}/README.md")
        message = messages[index % len(messages)]
        if index >= len(messages):
            message += f" (follow-up {index - len(messages) + 1})"
        iso = stamps[index].strftime("%Y-%m-%dT%H:%M:%S%z")
        git("commit", "-m", message,
            env={"GIT_AUTHOR_DATE": iso, "GIT_COMMITTER_DATE": iso})
        log(f"    [{stamps[index].strftime('%H:%M:%S')}] {message}")


def print_summary(rows):
    log("\n" + "=" * 52)
    log(f"{'Day':<8}{'Date':<14}{'Commits':>8}   Topic")
    log("-" * 52)
    for number, day_iso, commits, topic in rows:
        log(f"Day-{number:02d} {day_iso:<14}{commits:>6}   {topic[:40]}")
    log("-" * 52)
    log(f"Total commits: {sum(r[2] for r in rows)}")
    log("=" * 52)


def main():
    log("=== Backdated commit pipeline: Economics-for-Engineers-Quantitative-Analysis ===")
    prepare_repository()
    configure_remote()
    minimum = ask_int("Minimum commits per day", 2)
    maximum = ask_int("Maximum commits per day", 5, minimum)
    rows = []
    for number in range(1, TOTAL_DAYS + 1):
        folder, meta = load_day(number)
        commits = random.randint(minimum, maximum)
        log(f"\nDay-{number:02d} ({meta['date']}): {commits} commit(s) - {meta['topic'][:60]}")
        commit_day(number, folder, meta, commits)
        rows.append((number, meta["date"], commits, meta["topic"]))
    print_summary(rows)
    answer = input("Push all commits to origin main now? [y/N]: ").strip().lower()
    if answer == "y":
        log("Pushing to origin main ...")
        result = git("push", "-u", "origin", "main", timeout=PUSH_TIMEOUT, check=False)
        log((result.stdout + result.stderr).strip() or "Push finished.")
        log("Push succeeded." if result.returncode == 0 else "Push failed - see the message above.")
    else:
        log("Skipped push. Run `git push -u origin main` whenever you are ready.")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        log("\nInterrupted by user.")
        sys.exit(1)
    except RuntimeError as error:
        log(f"\nERROR: {error}")
        sys.exit(1)
