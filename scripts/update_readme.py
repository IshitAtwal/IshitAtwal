"""Refreshes the auto-generated blocks in README.md (stdlib only).
Adapted from github.com/LondheShubham153/LondheShubham153 (Apache-2.0); modified for Ishit Atwal.
  numbers : live GitHub totals      recent : six most recently pushed own repos
"""
import datetime, json, os, pathlib, re, urllib.request

USER = "IshitAtwal"
HIDE = {USER, f"{USER}.github.io"}  # add repo names here to keep them out of "Recently updated"
ROOT = pathlib.Path(__file__).resolve().parent.parent
README, STATS = ROOT / "README.md", ROOT / "stats.json"

def get(url):
    h = {"User-Agent": "profile-readme-updater"}
    if os.environ.get("GITHUB_TOKEN"):
        h["Authorization"] = "Bearer " + os.environ["GITHUB_TOKEN"]
    with urllib.request.urlopen(urllib.request.Request(url, headers=h), timeout=30) as r:
        return json.load(r)

def numbers(u, repos):
    langs = len({r["language"] for r in repos if r["language"]})
    return f"**{u['public_repos']}** public repos · **{langs}** languages used · **{u['followers']}** GitHub followers"

def recent(repos, n=6):
    own = [r for r in repos if not r["fork"] and r["name"] not in HIDE and r["size"] > 0]
    own.sort(key=lambda r: r["pushed_at"], reverse=True)
    rows = ["| Repository | Language | Last push |", "| --- | --- | --- |"]
    for r in own[:n]:
        d = datetime.date.fromisoformat(r["pushed_at"][:10])
        rows.append(f"| [**{r['name']}**]({r['html_url']}) | {r['language'] or '-'} | {d.day} {d:%b %Y} |")
    return "\n".join(rows)

def replace(text, name, body):
    pat = re.compile(rf"(<!--START_SECTION:{name}-->).*?(<!--END_SECTION:{name}-->)", re.S)
    if not pat.search(text):
        raise SystemExit(f"marker {name} missing in README.md")
    return pat.sub(lambda m: f"{m[1]}\n{body}\n{m[2]}", text)

if __name__ == "__main__":
    user = get(f"https://api.github.com/users/{USER}")
    repos = get(f"https://api.github.com/users/{USER}/repos?per_page=100")
    t = README.read_text(encoding="utf-8")
    t = replace(t, "numbers", numbers(user, repos))
    t = replace(t, "recent", recent(repos))
    README.write_text(t, encoding="utf-8")
    STATS.write_text(json.dumps({"repos": user["public_repos"]}) + "\n")
    print("README updated")
