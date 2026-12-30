"""Generate only the marked portion of README.md. Python 3.10+, standard library."""
from datetime import datetime
import json
import os
from pathlib import Path
import re
from urllib.parse import quote
from urllib.request import Request, urlopen

OWNER = "boby231981"
ROOT = Path(__file__).resolve().parents[1]
START, END = "<!-- catalog:start -->", "<!-- catalog:end -->"
PROXY = "SRM-Reverse-Proxy-Pro"
API = "https://api.github.com"


def pages(path):
    for page in range(1, 1001):
        req = Request(f"{API}{path}?per_page=100&page={page}", headers={
            "Accept": "application/vnd.github+json",
            "Authorization": "Bearer " + os.environ["GH_TOKEN"],
            "User-Agent": "Just4IT-SRM-Catalog",
        })
        with urlopen(req, timeout=25) as response:
            batch = json.load(response)
        if not isinstance(batch, list):
            raise ValueError("Unexpected GitHub response")
        yield from batch
        if len(batch) < 100:
            return
    raise RuntimeError("Pagination limit exceeded")


def text(value):
    # Avoid injecting Markdown, HTML, table cells or GitHub mentions.
    return ''.join(ch if ch.isalnum() or ch in " .,:;!+()–/-" else f"&#{ord(ch)};"
                   for ch in ' '.join(value.split())[:220])


def discover(fetch=pages):
    repos = {}
    for r in fetch(f"/users/{OWNER}/repos"):
        name = r["name"]
        if (r["owner"]["login"].lower() != OWNER.lower() or r["private"]
                or r.get("disabled") or not re.fullmatch(r"SRM-[A-Za-z0-9._-]+",name)):
            continue
        visible = []
        if not r.get("archived"):
            for release in fetch(f"/repos/{OWNER}/{name}/releases"):
                if not release["draft"] and release.get("published_at"):
                    visible.append(release)
        repos[name] = (r, visible)
    if not repos:
        raise RuntimeError("Refusing to overwrite the catalog with an empty result")
    return repos


def render(repos):
    lines = []
    total = 0
    for name in sorted(repos, key=lambda n:(repos[n][0].get('archived', False),n.lower())):
        repo, releases = repos[name]
        url = f"https://github.com/{OWNER}/{name}"
        title = name[4:].replace("-", " ").replace("_"," ")
        icon = ""
        if name == PROXY:
            title = "Reverse Proxy Pro Community"
            icon = '<img src="assets/reverse-proxy.png" width="36" alt=""> '
        desc = repo.get('description') or "See the project for setup instructions and compatibility."
        lines.extend([f'### {icon}[{text(title)}]({url})', "",text(desc),""])
        if repo.get("archived") or repo.get("fork"):
            state = "Archived" if repo.get("archived") else "Fork"
            lines.extend([f"**{state}** · [View project]({url})",""])
            continue
        if not releases:
            lines.extend([f"**No public release yet** · [View project]({url})",""])
            continue
        latest = max(releases,key=lambda x:x["published_at"])
        tag = latest["tag_name"]
        link = url+"/releases/tag/"+quote(tag,safe="")
        preview = latest["prerelease"] or (name==PROXY and tag=="v1.4.0-0006")
        state = "Community preview" if preview else "Release"
        if name==PROXY and tag=="v1.4.0-0006":
            lines.extend(["**RT6600ax** · SRM 1.3 · Cypress ARM64 · Unsigned preview, hardware validation pending",""])
        assets = [a for a in latest["assets"] if a["state"]=="uploaded"]
        spks = [a for a in assets if a["name"].lower().endswith(".spk")]
        downloads = sum(a['download_count'] for a in spks)
        total += downloads
        when = datetime.fromisoformat(latest["published_at"][:10]).strftime("%d %b %Y").lstrip("0")
        def asset_link(a):
            prefix = url+"/releases/download/"
            raw = a['browser_download_url']
            if not raw.startswith(prefix):
                raise ValueError("Unexpected asset host or repository")
            return prefix+quote(raw[len(prefix):],safe="/%._-+")
        actions = []
        if len(spks)==1:
            actions.append(f"[**Download SPK ↓**]({asset_link(spks[0])})")
        elif spks:
            actions.append(f"[**Choose an SPK ↓**]({link})")
        for a in assets:
            if a["name"].lower() in {"sha256sums.txt","sha256sums","checksums.txt"}:
                actions.append(f"[Checksums]({asset_link(a)})")
                break
        actions.extend([f"[Release notes]({link})",f"[All versions]({url}/releases)",f"[Issues]({url}/issues)" if repo.get("has_issues") else f"[Project]({url})"])
        count = f"{downloads:,} SPK downloads" if spks else "No SPK attached"
        lines.extend([f"{state} **{text(tag)}** · {when} · {count}",""," · ".join(actions),""])
    qty=len(repos)
    return "\n".join([f"**{qty} {'project' if qty==1 else 'projects'}** · {total:,} SPK downloads across the releases shown",""]+lines).rstrip()


def update(path, content):
    old=path.read_text(encoding="utf-8")
    if old.count(START)!=1 or old.count(END)!=1 or old.index(END)<old.index(START):
        raise ValueError("Missing or duplicate catalog markers")
    new=old.split(START)[0]+START+"\n\n"+content+"\n\n"+END+old.split(END)[1]
    if new!=old:
        path.write_text(new,encoding="utf-8")


if __name__=="__main__":
    update(ROOT/"README.md",render(discover()))
