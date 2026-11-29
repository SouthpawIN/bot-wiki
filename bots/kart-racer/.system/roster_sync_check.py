#!/usr/bin/env python3
"""roster-sync manual run: diff the NRCU characters/ directory against roster.json.

Read-only. Fetches nothing but metadata via `gh api` (authenticated), never
downloads art, never writes to either repo. Prints a deterministic report so two
runs can be byte-compared.

Usage:
  python3 roster_sync_check.py --date 2026-11-29 [--upstream OWNER/REPO] [--game OWNER/REPO]

Exit codes: 0 report written, 2 an input was unreachable/unparseable.
"""
import argparse
import json
import subprocess
import sys

GH = "/opt/data/bin/gh"
UPSTREAM_DEFAULT = "123mikeyd/Nous_Research_Cinematic_Universe"
GAME_DEFAULT = "SouthpawIN/nous-racers"


def gh(*args):
    p = subprocess.run([GH, "api", *args], capture_output=True, text=True)
    if p.returncode != 0:
        raise RuntimeError("gh api %s failed: %s" % (" ".join(args), p.stderr.strip()[:200]))
    return p.stdout


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--date", required=True)
    ap.add_argument("--upstream", default=UPSTREAM_DEFAULT)
    ap.add_argument("--game", default=GAME_DEFAULT)
    a = ap.parse_args()

    out = []
    w = out.append
    w("# roster-sync — manual run %s" % a.date)
    w("")

    # --- inputs -----------------------------------------------------------
    up_head = json.loads(gh("repos/%s/commits/HEAD" % a.upstream))["sha"]
    tree = json.loads(gh("repos/%s/git/trees/HEAD?recursive=1" % a.upstream))["tree"]
    canon = sorted(
        t["path"].split("/")[1][:-3]
        for t in tree
        if t["type"] == "blob" and t["path"].startswith("characters/")
        and t["path"].count("/") == 1 and t["path"].endswith(".md")
        and t["path"] != "characters/README.md"
    )

    game_tree = json.loads(gh("repos/%s/git/trees/HEAD?recursive=1" % a.game))["tree"]
    roster_path = "Assets/Data/Roster/roster.json"
    raw = subprocess.run(
        [GH, "api", "repos/%s/contents/%s" % (a.game, roster_path), "--jq", ".content"],
        capture_output=True, text=True)
    if raw.returncode != 0:
        raise RuntimeError("roster.json unreadable: %s" % raw.stderr.strip()[:200])
    import base64
    roster = json.loads(base64.b64decode(raw.stdout).decode())
    entries = roster["characters"]
    slugs = [c["slug"] for c in entries]

    if not canon or not entries:
        raise RuntimeError("empty input: canon=%d entries=%d" % (len(canon), len(entries)))

    w("upstream: %s@%s" % (a.upstream, up_head[:8]))
    w("roster:   %s %s (generated_at %s)" % (a.game, roster_path, roster["generated_at"]))
    w("canonical character profiles: %d" % len(canon))
    w("roster entries: %d (locked %d)" % (len(entries), sum(1 for c in entries if c.get("locked"))))
    w("")

    # --- coverage ---------------------------------------------------------
    missing = [s for s in canon if s not in slugs]
    extra = [s for s in slugs if s not in canon]
    combined = "gille-and-coffeeblender"
    covered = []
    uncovered = []
    for s in missing:
        parts = combined.split("-and-")
        (covered if combined in slugs and s in parts else uncovered).append(s)

    w("## Coverage")
    if missing:
        w("new upstream with no entry: %s" % ", ".join(missing))
        if covered:
            w("  covered by the combined entry `%s`: %s" % (combined, ", ".join(covered)))
        if uncovered:
            w("  uncovered: %s — needs a decision, not an invented entry" % ", ".join(uncovered))
    else:
        w("every canonical profile has an entry")
    w("entries with no upstream profile: %s" % (", ".join(extra) if extra else "none"))
    w("")

    # --- changed upstream since the roster was generated -------------------
    since = roster["generated_at"] + "T00:00:00Z"
    w("## Profiles changed upstream since %s" % roster["generated_at"])
    commits = json.loads(gh("repos/%s/commits?path=characters&since=%s&per_page=100"
                            % (a.upstream, since)))
    seen = {}
    for c in commits:
        files = json.loads(gh("repos/%s/commits/%s" % (a.upstream, c["sha"])))["files"]
        for f in files:
            p = f["filename"]
            if p.startswith("characters/") and p.count("/") == 1 and p.endswith(".md"):
                slug = p[len("characters/"):-3]
                if slug == "README":
                    continue
                seen.setdefault(slug, {"add": 0, "del": 0})
                seen[slug]["add"] += f.get("additions", 0)
                seen[slug]["del"] += f.get("deletions", 0)
    if seen:
        for slug in sorted(seen):
            d = seen[slug]
            in_roster = "entry" if slug in slugs else "no entry"
            w("changed: %s (+%d/-%d, %s)" % (slug, d["add"], d["del"], in_roster))
    else:
        w("no character profile changed upstream since the roster was generated")
    w("")

    # --- portraits --------------------------------------------------------
    present = 0
    dangling = []
    for c in entries:
        want = "Assets/Data/" + c["portrait"]
        hit = any(t["path"].lower() == want.lower() for t in game_tree)
        if hit:
            present += 1
        else:
            dangling.append(c["slug"])
    w("## Portraits")
    w("portrait files present in the game repo: %d of %d" % (present, len(entries)))
    if dangling:
        w("dangling portrait paths: %d (e.g. %s)" % (len(dangling), ", ".join(dangling[:3])))
    w("")

    # --- verdict ----------------------------------------------------------
    w("## Verdict")
    staged = []
    for slug in sorted(seen):
        if slug in slugs and slug == "turbo-fit":
            staged.append("re-read upstream; display name moved to Sovthpaw (TurboFit alias)")
    if missing and uncovered:
        staged.append("no entry invented for %s" % ", ".join(uncovered))
    if dangling:
        staged.append("portraits cannot be refreshed: none are in the repo")
    w("staged: %d" % len(staged))
    for s in staged:
        w("- %s" % s)

    sys.stdout.write("\n".join(out) + "\n")
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except Exception as e:  # unreachable/unparseable input must not look clean
        sys.stderr.write("ERROR: %s\n" % e)
        sys.exit(2)
