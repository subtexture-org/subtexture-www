#!/usr/bin/env python3
"""Sync README.md and docs/**/*.md from subtexture-org repos into /docs/<slug>/.

Usage:
    python3 scripts/sync_external.py [--local | --remote] [--repos-dir PATH] [--with-ontologies]

In --local mode (default), reads sibling checkouts under --repos-dir (default: ../).
In --remote mode (CI / GitHub Actions), shallow-clones main of each repo in _data/repos.yml.
Generated directories (docs/, ontology/, _data/docs_nav.yml) are gitignored in subtexture-www.
"""
from __future__ import annotations

import argparse
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

SITE_ROOT = Path(__file__).resolve().parent.parent
REPOS_YML = SITE_ROOT / "_data" / "repos.yml"
DOCS_OUT = SITE_ROOT / "docs"
DOCS_NAV_OUT = SITE_ROOT / "_data" / "docs_nav.yml"
GITHUB_ORG = "https://github.com/subtexture-org"

DATE_PREFIX_RE = re.compile(r"^\d{4}[-_]\d{2}[-_]\d{2}[-_]+")
MD_LINK_RE = re.compile(r"(!?\[[^\]]*\])\(([^)\s]+)(\s+\"[^\"]*\")?\)")


def load_repos_manifest(path: Path) -> list[dict]:
    """Parse _data/repos.yml without requiring PyYAML."""
    entries: list[dict] = []
    cur: dict | None = None
    for raw in path.read_text(encoding="utf-8").splitlines():
        line = raw.strip()
        if not line or line.startswith("#"):
            continue
        if line.startswith("- "):
            if cur is not None:
                entries.append(cur)
            cur = {}
            line = line[2:].strip()
        if cur is not None and ":" in line:
            k, v = line.split(":", 1)
            v = v.strip()
            if (v.startswith('"') and v.endswith('"')) or (v.startswith("'") and v.endswith("'")):
                v = v[1:-1]
            cur[k.strip()] = v
    if cur is not None:
        entries.append(cur)
    return entries


def git_head_sha(repo_dir: Path) -> str:
    try:
        return subprocess.check_output(
            ["git", "-C", str(repo_dir), "rev-parse", "--short", "HEAD"],
            text=True,
            stderr=subprocess.DEVNULL,
        ).strip()
    except Exception:
        return ""


def normalize_doc_slug(rel_path: Path) -> str:
    """Turn docs/2026_12_10_HORAE_HTTP_API.md or docs/using/getting-started.md into a clean URL slug."""
    parts = list(rel_path.parts)
    if parts and parts[0] == "docs":
        parts = parts[1:]
    stem = Path(parts[-1]).stem
    stem = DATE_PREFIX_RE.sub("", stem)
    stem = re.sub(r"[_\s]+", "-", stem).strip("-").lower()
    dir_parts = [re.sub(r"[_\s]+", "-", p).strip("-").lower() for p in parts[:-1]]
    return "/".join(dir_parts + [stem]) if dir_parts else stem


def extract_title_and_strip_h1(md: str, fallback: str) -> tuple[str, str]:
    """Extract first top-level '# Heading' and strip it so Jekyll renders only one <h1>."""
    lines = md.splitlines()
    # Strip any existing YAML frontmatter
    if lines and lines[0].strip() == "---":
        for i in range(1, len(lines)):
            if lines[i].strip() == "---":
                lines = lines[i + 1 :]
                break
    title = fallback
    out_lines = []
    stripped_h1 = False
    in_fence = False
    for line in lines:
        if line.strip().startswith("```"):
            in_fence = not in_fence
            out_lines.append(line)
            continue
        if not in_fence and not stripped_h1:
            m = re.match(r"^#\s+(.+?)\s*#*\s*$", line)
            if m:
                title = m.group(1).strip()
                stripped_h1 = True
                continue
        out_lines.append(line)
    return title, "\n".join(out_lines).lstrip("\n")


def escape_liquid(md: str) -> str:
    """Protect any '{{' or '{%' in synced repo docs from Liquid template evaluation."""
    if "{{" not in md and "{%" not in md:
        return md
    # Wrap occurrences safely outside existing raw blocks
    md = md.replace("{%", "{% raw %}{%{% endraw %}")
    md = md.replace("{{", "{% raw %}{{{% endraw %}")
    return md


def rewrite_links(
    md: str,
    *,
    source_rel: Path,
    repo_name: str,
    file_url_map: dict[str, str],
) -> str:
    """Rewrite relative Markdown links to synced /docs/ URLs or GitHub blob URLs."""
    source_dir = source_rel.parent
    out_lines = []
    in_fence = False

    def repl(match: re.Match) -> str:
        prefix, target, title_opt = match.group(1), match.group(2), match.group(3) or ""
        if target.startswith(("http://", "https://", "mailto:", "#", "/")):
            return match.group(0)
        # Split anchor if present
        if "#" in target:
            path_part, anchor = target.split("#", 1)
            anchor = "#" + anchor
        else:
            path_part, anchor = target, ""
        if not path_part:
            return match.group(0)

        resolved = Path(os.path.normpath(str(source_dir / path_part)))
        norm_key = resolved.as_posix().lstrip("./")
        if norm_key in file_url_map:
            return f"{prefix}({file_url_map[norm_key]}{anchor}{title_opt})"
        # Otherwise link to GitHub blob on main
        gh_url = f"{GITHUB_ORG}/{repo_name}/blob/main/{norm_key}{anchor}"
        return f"{prefix}({gh_url}{title_opt})"

    for line in md.splitlines():
        if line.strip().startswith("```"):
            in_fence = not in_fence
            out_lines.append(line)
            continue
        if in_fence:
            out_lines.append(line)
        else:
            out_lines.append(MD_LINK_RE.sub(repl, line))
    return "\n".join(out_lines) + "\n"


def yaml_quote(s: str) -> str:
    return json.dumps(s, ensure_ascii=False)


def render_frontmatter(fields: dict[str, str]) -> str:
    lines = ["---"]
    for k, v in fields.items():
        if v:
            lines.append(f"{k}: {yaml_quote(v)}")
    lines.append("---\n")
    return "\n".join(lines)


def clone_remote_repos(repos: list[dict], dest: Path, include_ontology_repo: bool) -> None:
    token = os.environ.get("GITHUB_TOKEN") or os.environ.get("SUBTEXTURE_CLONE_TOKEN")
    names = [r["repo"] for r in repos]
    if include_ontology_repo and "subtexture_ontology" not in names:
        names.append("subtexture_ontology")
    for extra in ("git-lex-kit-canon", "git-lex-kit-commonplace", "git-lex-kit-autoknow"):
        if include_ontology_repo and extra not in names:
            names.append(extra)

    for name in names:
        url = (
            f"https://x-access-token:{token}@github.com/subtexture-org/{name}.git"
            if token
            else f"https://github.com/subtexture-org/{name}.git"
        )
        target = dest / name
        res = subprocess.run(
            ["git", "clone", "--depth", "1", "--branch", "main", url, str(target)],
            capture_output=True,
            text=True,
        )
        if res.returncode != 0:
            print(f"warning: could not clone {name}: {res.stderr.strip()}", file=sys.stderr)


def sync_docs(repos: list[dict], repos_dir: Path) -> None:
    if DOCS_OUT.exists():
        shutil.rmtree(DOCS_OUT)
    DOCS_OUT.mkdir(parents=True, exist_ok=True)

    docs_nav: dict[str, list[dict]] = {}
    coverage_rows: list[tuple[dict, list[dict]]] = []

    for entry in repos:
        slug = entry["slug"]
        repo_name = entry["repo"]
        repo_dir = repos_dir / repo_name
        if not repo_dir.exists():
            print(f"warning: missing local repo {repo_dir}", file=sys.stderr)
            continue

        sha = git_head_sha(repo_dir)
        readme = repo_dir / "README.md"
        docs_dir = repo_dir / "docs"
        doc_files = sorted(docs_dir.rglob("*.md")) if docs_dir.exists() else []

        # Build file -> URL map for link rewriting
        file_url_map: dict[str, str] = {}
        if readme.exists():
            file_url_map["README.md"] = f"/docs/{slug}/"
        doc_records: list[tuple[Path, str, str]] = []
        for df in doc_files:
            rel = df.relative_to(repo_dir)
            dslug = normalize_doc_slug(rel)
            url = f"/docs/{slug}/{dslug}/"
            file_url_map[rel.as_posix()] = url
            doc_records.append((rel, dslug, url))

        app_nav: list[dict] = []

        # 1. Sync README.md -> docs/<slug>/index.md
        if readme.exists():
            raw = readme.read_text(encoding="utf-8", errors="replace")
            title, body = extract_title_and_strip_h1(raw, entry["title"])
            body = rewrite_links(body, source_rel=Path("README.md"), repo_name=repo_name, file_url_map=file_url_map)
            body = escape_liquid(body)
            fm = render_frontmatter(
                {
                    "layout": "reference",
                    "title": title,
                    "permalink": f"/docs/{slug}/",
                    "description": entry.get("summary", ""),
                    "app": slug,
                    "source_repo": repo_name,
                    "source_path": "README.md",
                    "source_sha": sha,
                }
            )
            out_dir = DOCS_OUT / slug
            out_dir.mkdir(parents=True, exist_ok=True)
            (out_dir / "index.md").write_text(fm + body, encoding="utf-8")
            app_nav.append({"title": "Overview (README)", "url": f"/docs/{slug}/"})

        # 2. Sync docs/**/*.md -> docs/<slug>/<dslug>/index.md
        for rel, dslug, url in doc_records:
            raw = (repo_dir / rel).read_text(encoding="utf-8", errors="replace")
            fallback_title = dslug.replace("/", " — ").replace("-", " ").title()
            title, body = extract_title_and_strip_h1(raw, fallback_title)
            body = rewrite_links(body, source_rel=rel, repo_name=repo_name, file_url_map=file_url_map)
            body = escape_liquid(body)
            fm = render_frontmatter(
                {
                    "layout": "reference",
                    "title": title,
                    "permalink": url,
                    "description": f"{entry['title']} reference: {title}.",
                    "app": slug,
                    "source_repo": repo_name,
                    "source_path": rel.as_posix(),
                    "source_sha": sha,
                }
            )
            out_dir = DOCS_OUT / slug / dslug
            out_dir.mkdir(parents=True, exist_ok=True)
            (out_dir / "index.md").write_text(fm + body, encoding="utf-8")
            app_nav.append({"title": title, "url": url})

        docs_nav[slug] = app_nav
        coverage_rows.append((entry, app_nav))

    # Write _data/docs_nav.yml (JSON is valid YAML for Jekyll)
    DOCS_NAV_OUT.write_text(json.dumps(docs_nav, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    # Write /docs/index.md coverage index
    groups: dict[str, list[tuple[dict, list[dict]]]] = {}
    for entry, nav in coverage_rows:
        groups.setdefault(entry.get("group", "Other"), []).append((entry, nav))

    index_lines = [
        render_frontmatter(
            {
                "layout": "reference",
                "title": "Reference documentation",
                "permalink": "/docs/",
                "description": "Synced READMEs and operator reference guides from every Subtexture repository.",
            }
        ),
        "Every program and kit in Subtexture keeps its own `README.md` and operator reference docs inside its repository. This index pulls them together into one place so you can browse commands, configuration, and HTTP APIs without hopping across repositories.\n",
    ]

    for group_name, items in groups.items():
        index_lines.append(f"\n## {group_name}\n")
        index_lines.append("| Component | Summary | Reference pages |")
        index_lines.append("|---|---|---|")
        for entry, nav in items:
            slug = entry["slug"]
            extra = [n for n in nav if n["url"] != f"/docs/{slug}/"]
            if extra:
                links = f"[README](/docs/{slug}/)" + "".join(
                    f" · [{n['title']}]({n['url']})" for n in extra[:4]
                )
                if len(extra) > 4:
                    links += f" · *+{len(extra) - 4} more*"
            else:
                links = f"[README](/docs/{slug}/) *(README only)*"
            index_lines.append(f"| [**{entry['title']}**](/docs/{slug}/) | {entry.get('summary', '')} | {links} |")

    (DOCS_OUT / "index.md").write_text("\n".join(index_lines) + "\n", encoding="utf-8")
    total_pages = sum(len(n) for _, n in coverage_rows)
    print(f"Synced {len(coverage_rows)} repos ({total_pages} reference pages) into {DOCS_OUT}")


def sync_ontologies(repos_dir: Path) -> None:
    ont_repo = repos_dir / "subtexture_ontology"
    if not ont_repo.exists():
        print(f"warning: subtexture_ontology repo not found at {ont_repo}", file=sys.stderr)
        return
    env = os.environ.copy()
    env["SUBTEXTURE_REPOS_DIR"] = str(repos_dir)
    for script in ("build_unified.py", "build_spine.py", "build_shape.py"):
        subprocess.run(["uv", "run", f"scripts/{script}"], cwd=str(ont_repo), env=env, check=True)
    subprocess.run(
        [
            "uv",
            "run",
            "scripts/build_w3c_site.py",
            "--out",
            str(SITE_ROOT / "ontology"),
            "--repos-dir",
            str(repos_dir),
        ],
        cwd=str(ont_repo),
        env=env,
        check=True,
    )


def main() -> None:
    ap = argparse.ArgumentParser()
    mode = ap.add_mutually_exclusive_group()
    mode.add_argument("--local", action="store_true", help="Read sibling checkouts from --repos-dir (default)")
    mode.add_argument("--remote", action="store_true", help="Shallow-clone main from GitHub into a temp directory")
    ap.add_argument("--repos-dir", default=str(SITE_ROOT.parent), help="Directory containing subtexture-org repos")
    ap.add_argument("--with-ontologies", action="store_true", help="Also rebuild /ontology/ via subtexture_ontology")
    args = ap.parse_args()

    repos = load_repos_manifest(REPOS_YML)

    if args.remote:
        with tempfile.TemporaryDirectory(prefix="subtexture-sync-") as tmp:
            tmp_dir = Path(tmp)
            clone_remote_repos(repos, tmp_dir, include_ontology_repo=args.with_ontologies)
            sync_docs(repos, tmp_dir)
            if args.with_ontologies:
                sync_ontologies(tmp_dir)
    else:
        repos_dir = Path(args.repos_dir)
        sync_docs(repos, repos_dir)
        if args.with_ontologies:
            sync_ontologies(repos_dir)


if __name__ == "__main__":
    main()
