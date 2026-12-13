#!/usr/bin/env python3
"""Audit documentation health across all subtexture-org repositories in _data/repos.yml.

Usage:
    python3 scripts/docs_audit.py [--repos-dir PATH] [--json]

Reports per repository:
  1. Missing standard reference pages (install-and-run, configuration, http-api/cli)
  2. Code commits since the last README.md or docs/ update (drift counter)
  3. Dated doc filenames (YYYY_MM_DD_*.md or YYYY-MM-DD-*.md) that should move to timeless slugs
  4. Broken relative Markdown links inside README.md and docs/**/*.md
"""
from __future__ import annotations

import argparse
import json
import os
import re
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from sync_external import DATE_PREFIX_RE, MD_LINK_RE, REPOS_YML, SITE_ROOT, load_repos_manifest, normalize_doc_slug

STANDARD_GROUPS = ("Stores", "Infrastructure")


def git_commits_since_docs(repo_dir: Path) -> int | None:
    """Count commits on HEAD since the latest commit touching README.md or docs/."""
    try:
        last_doc = subprocess.check_output(
            ["git", "-C", str(repo_dir), "log", "-n", "1", "--format=%H", "--", "README.md", "docs"],
            text=True,
            stderr=subprocess.DEVNULL,
        ).strip()
        if not last_doc:
            return None
        count = subprocess.check_output(
            ["git", "-C", str(repo_dir), "rev-list", "--count", f"{last_doc}..HEAD"],
            text=True,
            stderr=subprocess.DEVNULL,
        ).strip()
        return int(count)
    except Exception:
        return None


def find_broken_links(repo_dir: Path, md_files: list[Path]) -> list[str]:
    broken: list[str] = []
    for f in md_files:
        rel_dir = f.relative_to(repo_dir).parent
        in_fence = False
        for line in f.read_text(encoding="utf-8", errors="replace").splitlines():
            if line.strip().startswith("```"):
                in_fence = not in_fence
                continue
            if in_fence:
                continue
            for m in MD_LINK_RE.finditer(line):
                target = m.group(2)
                if target.startswith(("http://", "https://", "mailto:", "#", "/")):
                    continue
                path_part = target.split("#", 1)[0]
                if not path_part:
                    continue
                resolved = repo_dir / os.path.normpath(str(rel_dir / path_part))
                if not resolved.exists():
                    broken.append(f"{f.relative_to(repo_dir)} -> {target}")
    return broken


def audit_repo(entry: dict, repos_dir: Path) -> dict:
    repo_name = entry["repo"]
    repo_dir = repos_dir / repo_name
    if not repo_dir.exists():
        return {"repo": repo_name, "group": entry.get("group", ""), "missing_repo": True}

    readme = repo_dir / "README.md"
    docs_dir = repo_dir / "docs"
    doc_files = sorted(docs_dir.rglob("*.md")) if docs_dir.exists() else []
    all_md = ([readme] if readme.exists() else []) + doc_files

    slugs = {normalize_doc_slug(f.relative_to(repo_dir)) for f in doc_files}
    dated_files = [
        f.relative_to(repo_dir).as_posix()
        for f in doc_files
        if DATE_PREFIX_RE.match(f.name)
    ]

    missing_std: list[str] = []
    if entry.get("group") in STANDARD_GROUPS and repo_name not in ("tessera", "calamus"):
        if not any("install" in s or "getting-started" in s for s in slugs):
            missing_std.append("install-and-run")
        if not any("config" in s for s in slugs):
            missing_std.append("configuration")
        if not any("http-api" in s or "api" in s or "cli" in s for s in slugs):
            missing_std.append("http-api/cli")

    drift = git_commits_since_docs(repo_dir)
    broken = find_broken_links(repo_dir, all_md)

    return {
        "repo": repo_name,
        "group": entry.get("group", ""),
        "has_readme": readme.exists(),
        "doc_count": len(doc_files),
        "drift_commits": drift,
        "missing_standard": missing_std,
        "dated_files": dated_files,
        "broken_links": broken,
    }


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--repos-dir", default=str(SITE_ROOT.parent))
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args()

    repos = load_repos_manifest(REPOS_YML)
    repos_dir = Path(args.repos_dir)
    results = [audit_repo(r, repos_dir) for r in repos]

    if args.json:
        print(json.dumps(results, indent=2))
        return

    print(f"{'REPO':<20} {'DOCS':>4} {'DRIFT':>6} {'DATED':>5} {'BROKEN':>6}  MISSING STANDARD")
    print("-" * 78)
    for r in results:
        if r.get("missing_repo"):
            print(f"{r['repo']:<20}  MISSING LOCAL CHECKOUT")
            continue
        drift = "-" if r["drift_commits"] is None else str(r["drift_commits"])
        missing = ", ".join(r["missing_standard"]) if r["missing_standard"] else "ok"
        print(
            f"{r['repo']:<20} {r['doc_count']:>4} {drift:>6} {len(r['dated_files']):>5} {len(r['broken_links']):>6}  {missing}"
        )

    dated_all = [(r["repo"], f) for r in results for f in r.get("dated_files", [])]
    if dated_all:
        print("\nDated public docs to move to timeless slugs:")
        for repo, f in dated_all:
            print(f"  {repo}: {f}")

    broken_all = [(r["repo"], b) for r in results for b in r.get("broken_links", [])]
    if broken_all:
        print("\nBroken relative links:")
        for repo, b in broken_all:
            print(f"  {repo}: {b}")


if __name__ == "__main__":
    main()
