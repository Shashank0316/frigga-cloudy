"""Change Recipes prototype.

Learns from Git history which files usually change together, then tests
those suggestions on newer commits that it did not learn from.

Usage:
  python3 change_recipes.py /path/to/repo              run the backtest
  python3 change_recipes.py /path/to/repo some/file    show suggestions for one file
"""
import collections
import subprocess
import sys

MAX_FILES = 30        # skip very large commits (bulk edits add noise)
MIN_SUPPORT = 3       # a pair must change together at least this many times
MIN_CONFIDENCE = 0.6  # in at least this share of the changes to the first file
TOP_N = 5             # number of files to suggest


def read_commits(repo):
    log = subprocess.run(
        ["git", "-C", repo, "log", "--reverse", "--no-merges",
         "--name-only", "--format=@@%h"],
        capture_output=True, text=True, errors="replace", check=True).stdout
    commits = []
    for block in log.split("@@")[1:]:
        files = sorted({line for line in block.split("\n")[1:] if line})
        if 0 < len(files) <= MAX_FILES:
            commits.append(files)
    return commits


def learn(commits):
    single, pair = collections.Counter(), collections.defaultdict(collections.Counter)
    for files in commits:
        for a in files:
            single[a] += 1
            for b in files:
                if a != b:
                    pair[a][b] += 1
    return single, pair


def suggest(single, pair, start):
    found = [(n / single[start], n, f) for f, n in pair.get(start, {}).items()
             if n >= MIN_SUPPORT and n / single[start] >= MIN_CONFIDENCE]
    return [f for _, _, f in sorted(found, reverse=True)[:TOP_N]]


def add(single, pair, files):
    """Learn from one more commit."""
    new_single, new_pair = learn([files])
    single.update(new_single)
    for name, partners in new_pair.items():
        pair[name].update(partners)


def backtest(commits, train_share=0.8):
    cut = int(len(commits) * train_share)
    single, pair = learn(commits[:cut])
    cases = answered = shown = correct = useful = needed = 0
    for files in commits[cut:]:
        for start in files if len(files) > 1 else []:
            cases += 1
            actual = set(files) - {start}
            needed += len(actual)
            out = suggest(single, pair, start)
            if out:
                answered += 1
                shown += len(out)
                hits = len(actual.intersection(out))
                correct += hits
                useful += hits > 0
        # learn from this commit only after it has been tested
        add(single, pair, files)
    print(f"commits used: {len(commits)} (learned from {cut}, tested on {len(commits) - cut})")
    print(f"test cases: {cases}")
    print(f"cases with a suggestion: {answered} ({answered / cases:.0%})")
    print(f"suggestion lists with at least one correct file: {useful / answered:.0%}")
    print(f"precision (suggested files that were right): {correct / shown:.0%}")
    print(f"recall (needed files that were found): {correct / needed:.0%}")


if __name__ == "__main__":
    repo = sys.argv[1] if len(sys.argv) > 1 else "."
    commits = read_commits(repo)
    if len(sys.argv) > 2:
        single, pair = learn(commits)
        start = sys.argv[2]
        for name in suggest(single, pair, start):
            print(f"{pair[start][name]} of {single[start]} changes also touched {name}")
    else:
        backtest(commits)
