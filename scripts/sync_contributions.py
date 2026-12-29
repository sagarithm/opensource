#!/usr/bin/env python3
"""
Sync live public GitHub PR & Issue contribution data for @sagarithm and generate:
  - data/contributions.json
  - README.md
  - REPOS.md
  - ALL_PRS.md
  - ISSUES.md

Uses GITHUB_TOKEN from the environment (provided automatically in GitHub Actions)
and falls back to unauthenticated requests if absent.
"""
from __future__ import annotations

import datetime as dt
import json
import os
import urllib.error
import urllib.parse
import urllib.request
from collections import defaultdict
from pathlib import Path
from typing import Any, Dict, List

ROOT = Path(__file__).resolve().parent.parent
CURATED_PATH = ROOT / "data" / "curated.json"
OUT_JSON = ROOT / "data" / "contributions.json"
OUT_README = ROOT / "README.md"
OUT_REPOS = ROOT / "REPOS.md"
OUT_ALL = ROOT / "ALL_PRS.md"
OUT_ISSUES = ROOT / "ISSUES.md"


def gh_get(url: str) -> Dict[str, Any]:
    headers = {
        "Accept": "application/vnd.github+json",
        "User-Agent": "sagarithm-opensource-sync/2.0",
        "X-GitHub-Api-Version": "2022-11-28",
    }
    token = os.getenv("GITHUB_TOKEN", "").strip()
    if token:
        headers["Authorization"] = f"Bearer {token}"
    req = urllib.request.Request(url, headers=headers)
    with urllib.request.urlopen(req, timeout=20) as resp:
        return json.loads(resp.read().decode("utf-8"))


def fetch_search(query: str, exclude_owners: set[str]) -> List[Dict[str, Any]]:
    items: List[Dict[str, Any]] = []
    page = 1
    while page <= 5:
        q = urllib.parse.quote(query)
        url = f"https://api.github.com/search/issues?q={q}&sort=updated&order=desc&per_page=100&page={page}"
        data = gh_get(url)
        batch = data.get("items", [])
        if not batch:
            break
        for it in batch:
            repo_url = it.get("repository_url", "")
            repo_full = repo_url.rsplit("/repos/", 1)[-1] if "/repos/" in repo_url else ""
            if not repo_full:
                continue
            owner = repo_full.split("/", 1)[0].lower()
            if owner in exclude_owners:
                continue
            items.append(it)
        if len(batch) < 100:
            break
        page += 1
    return items


def fetch_repo_meta(repo_full: str, cache: Dict[str, Dict[str, Any]]) -> Dict[str, Any]:
    if repo_full in cache:
        return cache[repo_full]
    try:
        meta = gh_get(f"https://api.github.com/repos/{repo_full}")
        info = {
            "stars": meta.get("stargazers_count", 0),
            "language": meta.get("language") or "Mixed",
            "html_url": meta.get("html_url", f"https://github.com/{repo_full}"),
        }
    except urllib.error.HTTPError:
        info = {"stars": 0, "language": "Mixed", "html_url": f"https://github.com/{repo_full}"}
    cache[repo_full] = info
    return info


def classify_status(item: Dict[str, Any]) -> str:
    pr_info = item.get("pull_request") or {}
    if pr_info.get("merged_at"):
        return "MERGED"
    return "OPEN" if (item.get("state") or "open").lower() == "open" else "CLOSED"


def status_badge(status: str) -> str:
    return {
        "MERGED": "🟣 MERGED",
        "OPEN": "🟡 OPEN",
        "CLOSED": "🔴 CLOSED",
    }.get(status, status)


def fmt_date(iso: str | None) -> str:
    return iso[:10] if iso else "—"


def main() -> None:
    curated = json.loads(CURATED_PATH.read_text(encoding="utf-8"))
    username = curated.get("username", "sagarithm")
    exclude_owners = {o.lower() for o in curated.get("exclude_owners", [username])}

    raw_prs = fetch_search(f"author:{username} is:pr is:public", exclude_owners)
    raw_issues = fetch_search(f"author:{username} is:issue is:public", exclude_owners)
    repo_cache: Dict[str, Dict[str, Any]] = {}

    prs: List[Dict[str, Any]] = []
    for it in raw_prs:
        repo_full = it["repository_url"].rsplit("/repos/", 1)[-1]
        meta = fetch_repo_meta(repo_full, repo_cache)
        pr_info = it.get("pull_request") or {}
        prs.append(
            {
                "repo": repo_full,
                "repo_url": meta["html_url"],
                "stars": meta["stars"],
                "language": meta["language"],
                "number": it["number"],
                "title": it["title"].replace("|", "\\|"),
                "url": it["html_url"],
                "status": classify_status(it),
                "created_at": fmt_date(it.get("created_at")),
                "updated_at": fmt_date(it.get("updated_at")),
                "merged_at": fmt_date(pr_info.get("merged_at")),
            }
        )

    issues: List[Dict[str, Any]] = []
    for it in raw_issues:
        repo_full = it["repository_url"].rsplit("/repos/", 1)[-1]
        meta = fetch_repo_meta(repo_full, repo_cache)
        issues.append(
            {
                "repo": repo_full,
                "repo_url": meta["html_url"],
                "stars": meta["stars"],
                "language": meta["language"],
                "number": it["number"],
                "title": it["title"].replace("|", "\\|"),
                "url": it["html_url"],
                "status": "OPEN" if (it.get("state") or "open").lower() == "open" else "CLOSED",
                "created_at": fmt_date(it.get("created_at")),
                "updated_at": fmt_date(it.get("updated_at")),
            }
        )

    # Per-repo rollup
    by_repo: Dict[str, Dict[str, Any]] = defaultdict(
        lambda: {"stars": 0, "language": "Mixed", "repo_url": "", "merged": 0, "open": 0, "closed": 0, "issues": 0}
    )
    for r in prs:
        b = by_repo[r["repo"]]
        b["stars"] = r["stars"]
        b["language"] = r["language"]
        b["repo_url"] = r["repo_url"]
        b[r["status"].lower()] += 1
    for i in issues:
        b = by_repo[i["repo"]]
        b["stars"] = i["stars"]
        b["language"] = i["language"]
        b["repo_url"] = i["repo_url"]
        b["issues"] += 1

    merged = [r for r in prs if r["status"] == "MERGED"]
    opened = [r for r in prs if r["status"] == "OPEN"]
    closed = [r for r in prs if r["status"] == "CLOSED"]
    merged_repos = {r["repo"] for r in merged}
    total_stars = sum(v["stars"] for v in by_repo.values())
    languages = sorted({v["language"] for v in by_repo.values() if v["language"] and v["language"] != "Mixed"})
    now_str = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%d %H:%M UTC")

    payload = {
        "username": username,
        "updated_at": now_str,
        "stats": {
            "total_external_prs": len(prs),
            "merged_prs": len(merged),
            "open_prs": len(opened),
            "closed_prs": len(closed),
            "total_external_issues": len(issues),
            "unique_repos": len(by_repo),
            "merged_repos": len(merged_repos),
            "combined_repo_stars": total_stars,
            "languages": languages,
        },
        "repos": {k: dict(v) for k, v in sorted(by_repo.items(), key=lambda kv: (-kv[1]["merged"], -kv[1]["stars"]))},
        "prs": prs,
        "issues": issues,
    }
    OUT_JSON.parent.mkdir(parents=True, exist_ok=True)
    OUT_JSON.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")

    # 1. README.md
    readme: List[str] = [
        f"# Open Source Contributions — `@{username}`",
        "",
        "[![Sync Status](https://github.com/sagarithm/opensource/actions/workflows/sync.yml/badge.svg)](https://github.com/sagarithm/opensource/actions/workflows/sync.yml)",
        f"![Merged PRs](https://img.shields.io/badge/Merged%20PRs-{len(merged)}-8957e5)",
        f"![Open PRs](https://img.shields.io/badge/Open%20PRs-{len(opened)}-d29922)",
        f"![External Repos](https://img.shields.io/badge/Repos-{len(by_repo)}-1f6feb)",
        f"![Combined Stars](https://img.shields.io/badge/Combined%20Stars-{urllib.parse.quote(f'{total_stars:,}')}-2ea043)",
        "",
        "Live, auto-synced portfolio and **proof-of-contribution** record across external open source repositories.",
        "",
        f"> **Last synced:** `{now_str}` · Refreshed daily by GitHub Actions (`.github/workflows/sync.yml`)",
        "",
        "---",
        "",
        "## Snapshot",
        "",
        "| External PRs | Merged PRs | Open PRs | Issues Opened | Repos | Merged Repos | Combined Stars |",
        "| :---: | :---: | :---: | :---: | :---: | :---: | :---: |",
        f"| **{len(prs)}** | **{len(merged)}** | **{len(opened)}** | **{len(issues)}** | **{len(by_repo)}** | **{len(merged_repos)}** | **{total_stars:,}** |",
        "",
        f"**Languages:** {', '.join(f'`{l}`' for l in languages) if languages else '—'}",
        "",
        "---",
        "",
        "## Navigation",
        "- [REPOS.md](REPOS.md) — Every repository contributed to (stars, language, merged/open/closed counts)",
        "- [ALL_PRS.md](ALL_PRS.md) — Complete archive of all external pull requests",
        "- [ISSUES.md](ISSUES.md) — External bug reports & issues opened",
        "- [CONTRIBUTIONS.md](CONTRIBUTIONS.md) — Detailed historical engineering log & verification notes",
        "- [COLLABORATE.md](COLLABORATE.md) — Open to OSS, private & closed-source collaborations (contact info)",
        "- [case-studies/](case-studies/) — Technical deep dives on standout merged PRs",
        "- [data/contributions.json](data/contributions.json) — Machine-readable live snapshot",
        "",
        "---",
        "",
        "## Featured Merged Work",
        "",
        "| Repository | PR | Engineering Impact |",
        "|---|---|---|",
    ]
    for feat in curated.get("featured", []):
        readme.append(
            f"| [`{feat['repo']}`](https://github.com/{feat['repo']}) | [PR]({feat['pr_url']}) | {feat['impact']} |"
        )

    readme += [
        "",
        "---",
        "",
        f"## Merged Pull Requests ({len(merged)})",
        "",
        "| Repository | Stars | PR | Title | Merged |",
        "|---|---:|---|---|---|",
    ]
    for r in sorted(merged, key=lambda x: x["merged_at"], reverse=True):
        readme.append(
            f"| [`{r['repo']}`]({r['repo_url']}) | {r['stars']:,} | [#{r['number']}]({r['url']}) | {r['title']} | {r['merged_at']} |"
        )

    readme += [
        "",
        "---",
        "",
        f"## Open Pull Requests ({len(opened)})",
        "",
        "| Repository | Stars | PR | Title | Updated |",
        "|---|---:|---|---|---|",
    ]
    for r in sorted(opened, key=lambda x: x["updated_at"], reverse=True):
        readme.append(
            f"| [`{r['repo']}`]({r['repo_url']}) | {r['stars']:,} | [#{r['number']}]({r['url']}) | {r['title']} | {r['updated_at']} |"
        )

    for sprint in curated.get("review_sprints", []):
        readme += [
            "",
            "---",
            "",
            f"## {sprint['title']}",
            "",
            sprint["summary"],
            "",
        ]
        metrics = sprint.get("metrics", [])
        if metrics:
            readme.append("| " + " | ".join(m["label"] for m in metrics) + " |")
            readme.append("| " + " | ".join(":---:" for _ in metrics) + " |")
            readme.append("| " + " | ".join(f"**{m['value']}**" for m in metrics) + " |")
            readme.append("")
        categories = sprint.get("categories", [])
        if categories:
            readme += ["| Domain | Repositories |", "|---|---|"]
            for cat in categories:
                readme.append(f"| **{cat['name']}** | {cat['repos']} |")
            readme.append("")
        follow_ups = sprint.get("follow_up_prs", [])
        if follow_ups:
            readme += ["**Follow-up Fix PRs:**"]
            for pr in follow_ups:
                readme.append(f"- [`{pr['repo']}#{pr['number']}`]({pr['url']}) — {pr['note']}")
            readme.append("")

    readme += [
        "",
        "---",
        "",
        "## Repository Structure",
        "```text",
        "opensource/",
        "├── .github/workflows/sync.yml    # Daily auto-sync + manual workflow_dispatch",
        "├── scripts/sync_contributions.py # Fetches live PRs, issues, stars & languages",
        "├── data/",
        "│   ├── contributions.json        # Auto-generated JSON snapshot",
        "│   └── curated.json              # Manual featured highlights & config",
        "├── case-studies/                 # Deep-dive writeups for standout merged PRs",
        "├── README.md                     # Executive dashboard & live badges",
        "├── REPOS.md                      # Repository-by-repository contribution matrix",
        "├── ALL_PRS.md                    # Complete PR archive (merged/open/closed)",
        "├── ISSUES.md                     # External issues archive",
        "├── CONTRIBUTIONS.md              # Detailed historical engineering log",
        "└── COLLABORATE.md                # Open-source, private & closed-source collaboration CTA",
        "```",
        "",
        "---",
        "",
        "## Support & Sponsorship",
        "- **Ko-fi:** [ko-fi.com/sagarithm](https://ko-fi.com/sagarithm)",
        "- **PayPal:** [paypal.me/thesagarithm](https://paypal.me/thesagarithm)",
        "- **PhonePe / UPI (India):** `sagarithm@ybl`",
        "",
    ]
    OUT_README.write_text("\n".join(readme), encoding="utf-8")

    # 2. REPOS.md
    repo_lines: List[str] = [
        f"# Repositories Matrix — `@{username}`",
        "",
        f"Last synced: `{now_str}` · **{len(by_repo)}** external repositories (**{len(merged_repos)}** with merged PRs)",
        "",
        "| Repository | Stars | Language | Merged PRs | Open PRs | Closed PRs | Issues |",
        "|---|---:|---|---:|---:|---:|---:|",
    ]
    for repo_full, v in sorted(by_repo.items(), key=lambda kv: (-kv[1]["merged"], -kv[1]["open"], -kv[1]["stars"])):
        repo_lines.append(
            f"| [`{repo_full}`]({v['repo_url']}) | {v['stars']:,} | `{v['language']}` | **{v['merged']}** | {v['open']} | {v['closed']} | {v['issues']} |"
        )
    repo_lines.append("")
    OUT_REPOS.write_text("\n".join(repo_lines), encoding="utf-8")

    # 3. ALL_PRS.md
    all_lines: List[str] = [
        f"# All External Pull Requests — `@{username}`",
        "",
        f"Last synced: `{now_str}` · Total: **{len(prs)}** (`{len(merged)}` merged, `{len(opened)}` open, `{len(closed)}` closed)",
        "",
        "| Status | Repository | Stars | Lang | PR | Title | Updated |",
        "|---|---|---:|---|---|---|---|",
    ]
    for r in sorted(prs, key=lambda x: (x["status"] != "MERGED", x["status"] != "OPEN", x["updated_at"])):
        all_lines.append(
            f"| {status_badge(r['status'])} | [`{r['repo']}`]({r['repo_url']}) | {r['stars']:,} | `{r['language']}` | [#{r['number']}]({r['url']}) | {r['title']} | {r['updated_at']} |"
        )
    all_lines.append("")
    OUT_ALL.write_text("\n".join(all_lines), encoding="utf-8")

    # 4. ISSUES.md
    iss_lines: List[str] = [
        f"# External Issues Opened — `@{username}`",
        "",
        f"Last synced: `{now_str}` · Total: **{len(issues)}**",
        "",
        "| Status | Repository | Stars | Issue | Title | Updated |",
        "|---|---|---:|---|---|---|",
    ]
    for i in sorted(issues, key=lambda x: (x["status"] != "OPEN", x["updated_at"])):
        iss_lines.append(
            f"| {status_badge(i['status'])} | [`{i['repo']}`]({i['repo_url']}) | {i['stars']:,} | [#{i['number']}]({i['url']}) | {i['title']} | {i['updated_at']} |"
        )
    iss_lines.append("")
    OUT_ISSUES.write_text("\n".join(iss_lines), encoding="utf-8")

    print(
        f"SYNC_OK prs={len(prs)} merged={len(merged)} open={len(opened)} "
        f"closed={len(closed)} issues={len(issues)} repos={len(by_repo)}"
    )


if __name__ == "__main__":
    main()
