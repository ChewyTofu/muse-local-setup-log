#!/usr/bin/env python3
"""Hash IDs for agent documents.

Notation
--------
- Definition (visible in a heading): ``## Title [a1b2c3]``
- Reference / replacement: ``[[a1b2c3]]``

An ID is a stable random 6-character lowercase hex string assigned once.
It is not a content hash, so editing the text never changes the ID.

Registry layout (only inside muse-local-setup-log)::

    hash-registry/
      config.json                 repository name -> root path (editable)
      <repository>/agent/registry.json
      <repository>/user/registry.json

Each registry.json holds ``define`` (id -> string), ``section``
(id -> repository/document/line/lines/characters, where repository,
document and title are themselves define IDs) and ``order``
(section IDs in document order). User documents carry no hashes;
their registries stay empty and ``check`` enforces that.
"""
from __future__ import annotations

import argparse
import json
import re
import secrets
import sys
from pathlib import Path

ID_RE = re.compile(r"^[0-9a-f]{6}$")
HEADING_RE = re.compile(r"^(#{1,6})\s+(.*?)\s*\[([0-9a-f]{6})\]\s*$")
HEADING_ANY_RE = re.compile(r"^(#{1,6})\s+(.*\S)\s*$")
REF_RE = re.compile(r"\[\[([0-9a-f]{6})\]\]")
SKIP_DIRS = {".git", ".idea", ".venv", ".venv-windows-mcp", "node_modules",
             "build", "__pycache__", ".vs", "bin", "obj"}
AUDIENCES = ("agent", "user")


class HashIdError(Exception):
    pass


def new_id(taken: set[str], rand=secrets.token_hex) -> str:
    """Return a 6-hex ID not in ``taken`` (checked against Define+Section)."""
    for _ in range(100000):
        candidate = rand(3)
        if ID_RE.match(candidate) and candidate not in taken:
            return candidate
    raise HashIdError("could not generate a non-duplicate id")


def registry_path(root: Path, repo: str, audience: str) -> Path:
    return root / repo / audience / "registry.json"


def load_registry(path: Path) -> dict:
    if not path.exists():
        return {"define": {}, "section": {}, "order": []}
    data = json.loads(path.read_text(encoding="utf-8"))
    data.setdefault("define", {})
    data.setdefault("section", {})
    data.setdefault("order", [])
    return data


def save_registry(path: Path, data: dict) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2,
                               sort_keys=True) + "\n", encoding="utf-8")


def load_config(root: Path) -> dict[str, Path]:
    cfg_file = root / "config.json"
    if not cfg_file.exists():
        raise HashIdError(f"missing config: {cfg_file}")
    cfg = json.loads(cfg_file.read_text(encoding="utf-8"))
    repos = {}
    for name, rel in cfg["repositories"].items():
        p = Path(rel)
        repos[name] = p if p.is_absolute() else (root / p).resolve()
    return repos


def all_registries(root: Path, repos: dict) -> dict[tuple[str, str], dict]:
    return {(repo, aud): load_registry(registry_path(root, repo, aud))
            for repo in repos for aud in AUDIENCES}


def taken_ids(regs: dict) -> set[str]:
    taken: set[str] = set()
    for reg in regs.values():
        taken |= set(reg["define"]) | set(reg["section"])
    return taken


def audience_of(text: str) -> str | None:
    head = "\n".join(text.splitlines()[:12])
    if "대상: 에이전트용" in head or "Audience: this document is for agents" in head:
        return "agent"
    if "대상: 사용자용" in head or "Audience: this document is for users" in head:
        return "user"
    return None


def iter_markdown(repo_root: Path):
    for path in sorted(repo_root.rglob("*.md")):
        if any(part in SKIP_DIRS for part in path.relative_to(repo_root).parts):
            continue
        yield path


def sections_of(text: str):
    """Yield (id, title, level, start_line_1based, section_text)."""
    lines = text.splitlines(keepends=True)
    heads = []
    in_fence = False
    for i, line in enumerate(lines):
        if line.lstrip().startswith("```"):
            in_fence = not in_fence
            continue
        if in_fence:
            continue
        m = HEADING_ANY_RE.match(line.rstrip("\n"))
        if m:
            heads.append((i, len(m.group(1)), m.group(2)))
    for idx, (i, level, raw_title) in enumerate(heads):
        m = HEADING_RE.match(lines[i].rstrip("\n"))
        if not m:
            continue
        end = len(lines)
        for j, lvl, _ in heads[idx + 1:]:
            if lvl <= level:
                end = j
                break
        yield m.group(3), m.group(2), level, i + 1, "".join(lines[i:end])


def ensure_define(reg: dict, taken: set[str], text: str) -> str:
    for did, value in reg["define"].items():
        if value == text:
            return did
    did = new_id(taken)
    taken.add(did)
    reg["define"][did] = text
    return did


def scan(root: Path, repos: dict):
    """Return (found, problems, skipped).

    found[(repo, audience)] = list of section dicts in document order.
    """
    found = {(r, a): [] for r in repos for a in AUDIENCES}
    problems, skipped = [], 0
    seen: dict[str, str] = {}
    for repo, repo_root in repos.items():
        if not repo_root.is_dir():
            problems.append(f"repository root missing: {repo} -> {repo_root}")
            continue
        for path in iter_markdown(repo_root):
            text = path.read_text(encoding="utf-8", errors="strict")
            aud = audience_of(text)
            if aud is None:
                skipped += 1
                continue
            rel = path.relative_to(repo_root).as_posix()
            if aud == "user":
                for m in REF_RE.finditer(text):
                    problems.append(
                        f"user document carries hash [[{m.group(1)}]]: {repo}/{rel}")
                for sid, *_ in sections_of(text):
                    problems.append(
                        f"user document carries hash [{sid}]: {repo}/{rel}")
                continue
            for sid, title, _lvl, line, body in sections_of(text):
                where = f"{repo}/{rel}:{line}"
                # Same ID in the ko/en pair of one document is expected;
                # anywhere else it is a duplicate.
                pair = re.sub(r"\.ko\.md$|\.md$", "", rel)
                key = f"{repo}/{pair}"
                if sid in seen and seen[sid] != key:
                    problems.append(f"duplicate id [{sid}]: {seen[sid]} and {where}")
                seen.setdefault(sid, key)
                found[(repo, aud)].append({
                    "id": sid, "repository": repo, "document": rel,
                    "title": title, "line": line,
                    "lines": body.count("\n") + (0 if body.endswith("\n") else 1),
                    "characters": len(body), "body": body})
    return found, problems, skipped


def build_registries(root: Path, repos: dict, found: dict) -> dict:
    regs = all_registries(root, repos)
    taken = taken_ids(regs)
    for (repo, aud), items in found.items():
        reg = regs[(repo, aud)]
        # Keep existing defines (stable IDs); rebuild section/order.
        reg["section"] = {}
        reg["order"] = []
        for item in items:
            if item["id"] in reg["section"]:
                continue  # ko/en pair: first (ko sorts before en pair mate)
            reg["section"][item["id"]] = {
                "repository": ensure_define(reg, taken, item["repository"]),
                "document": ensure_define(reg, taken, item["document"]),
                "title": ensure_define(reg, taken, item["title"]),
                "line": item["line"], "lines": item["lines"],
                "characters": item["characters"]}
            reg["order"].append(item["id"])
    return regs


def cmd_update(args) -> int:
    root = Path(args.registry_root)
    repos = load_config(root)
    found, problems, skipped = scan(root, repos)
    if problems:
        for p in problems:
            print(f"ERROR {p}", file=sys.stderr)
        return 1
    regs = build_registries(root, repos, found)
    for (repo, aud), reg in regs.items():
        save_registry(registry_path(root, repo, aud), reg)
    total = sum(len(r["section"]) for r in regs.values())
    print(f"updated: {total} sections, {skipped} unmarked documents skipped")
    return 0


def cmd_check(args) -> int:
    root = Path(args.registry_root)
    repos = load_config(root)
    found, problems, skipped = scan(root, repos)
    # ko/en sync: an ID in a .ko.md must also be in its .md pair and back.
    by_doc: dict[str, set[str]] = {}
    for items in found.values():
        for it in items:
            by_doc.setdefault(f"{it['repository']}/{it['document']}",
                              set()).add(it["id"])
    for doc, ids in sorted(by_doc.items()):
        if doc.endswith(".ko.md"):
            pair = doc[:-6] + ".md"
        elif doc.endswith(".md"):
            pair = doc[:-3] + ".ko.md"
        else:
            continue
        if pair in by_doc:
            for missing in sorted(ids - by_doc[pair]):
                problems.append(f"ko/en sync: [{missing}] in {doc} not in {pair}")
    # Broken references and stale registry.
    regs = all_registries(root, repos)
    known = taken_ids(regs)
    for repo, repo_root in repos.items():
        if not repo_root.is_dir():
            continue
        for path in iter_markdown(repo_root):
            text = path.read_text(encoding="utf-8")
            if audience_of(text) != "agent":
                continue
            for m in REF_RE.finditer(text):
                if m.group(1) not in known:
                    rel = path.relative_to(repo_root).as_posix()
                    problems.append(f"unknown reference [[{m.group(1)}]]: {repo}/{rel}")
    expected = build_registries(root, repos, found)
    for key, reg in regs.items():
        exp = expected[key]
        if reg["section"] != exp["section"] or reg["order"] != exp["order"]:
            problems.append(f"stale registry: {key[0]}/{key[1]} (run update)")
    for p in problems:
        print(f"ERROR {p}", file=sys.stderr)
    print(f"check: {len(problems)} problems, {skipped} unmarked documents skipped")
    return 1 if problems else 0


def find_id(root: Path, repos: dict, sid: str):
    regs = all_registries(root, repos)
    for (repo, aud), reg in regs.items():
        if sid in reg["section"]:
            return repo, aud, reg, "section"
        if sid in reg["define"]:
            return repo, aud, reg, "define"
    return None


def cmd_get(args) -> int:
    root = Path(args.registry_root)
    repos = load_config(root)
    hit = find_id(root, repos, args.id)
    if not hit:
        print(f"ERROR unknown id {args.id}", file=sys.stderr)
        return 1
    repo, _aud, reg, kind = hit
    if kind == "define":
        print(reg["define"][args.id])
        return 0
    sec = reg["section"][args.id]
    doc = reg["define"][sec["document"]]
    text = (repos[repo] / doc).read_text(encoding="utf-8")
    for sid, _t, _l, _line, body in sections_of(text):
        if sid == args.id:
            sys.stdout.write(body if body.endswith("\n") else body + "\n")
            return 0
    print(f"ERROR section [{args.id}] not in {repo}/{doc} (run update)",
          file=sys.stderr)
    return 1


def cmd_new_id(args) -> int:
    root = Path(args.registry_root)
    repos = load_config(root)
    print(new_id(taken_ids(all_registries(root, repos))))
    return 0


def cmd_define(args) -> int:
    root = Path(args.registry_root)
    repos = load_config(root)
    if args.repo not in repos:
        print(f"ERROR unknown repository {args.repo}", file=sys.stderr)
        return 1
    regs = all_registries(root, repos)
    taken = taken_ids(regs)
    reg = regs[(args.repo, args.audience)]
    for did, value in reg["define"].items():
        if value == args.text:
            print(did)
            return 0
    did = args.id or new_id(taken)
    if not ID_RE.match(did) or did in taken:
        print(f"ERROR id {did} invalid or already used", file=sys.stderr)
        return 1
    reg["define"][did] = args.text
    save_registry(registry_path(root, args.repo, args.audience), reg)
    print(did)
    return 0


def define_map(root: Path, repos: dict) -> dict[str, str]:
    out = {}
    for reg in all_registries(root, repos).values():
        out.update(reg["define"])
    return out


def cmd_expand(args) -> int:
    root = Path(args.registry_root)
    repos = load_config(root)
    defines = define_map(root, repos)
    text = Path(args.file).read_text(encoding="utf-8")

    def repl(m):
        if m.group(1) not in defines:
            raise HashIdError(f"unknown reference [[{m.group(1)}]]")
        return defines[m.group(1)]

    try:
        out = REF_RE.sub(repl, text)
    except HashIdError as e:
        print(f"ERROR {e}", file=sys.stderr)
        return 1
    if args.write:
        Path(args.file).write_text(out, encoding="utf-8")
    else:
        sys.stdout.write(out)
    return 0


def cmd_substitute(args) -> int:
    root = Path(args.registry_root)
    repos = load_config(root)
    defines = define_map(root, repos)
    text = Path(args.file).read_text(encoding="utf-8")
    for did, value in sorted(defines.items(), key=lambda kv: -len(kv[1])):
        if value:
            text = text.replace(value, f"[[{did}]]")
    if args.write:
        Path(args.file).write_text(text, encoding="utf-8")
    else:
        sys.stdout.write(text)
    return 0


def cmd_assign(args) -> int:
    """Add visible IDs to headings of one agent document that lack them."""
    root = Path(args.registry_root)
    repos = load_config(root)
    taken = taken_ids(all_registries(root, repos))
    path = Path(args.file)
    lines = path.read_text(encoding="utf-8").splitlines(keepends=True)
    out, added, in_fence = [], 0, False
    for line in lines:
        if line.lstrip().startswith("```"):
            in_fence = not in_fence
        if not in_fence:
            m = HEADING_ANY_RE.match(line.rstrip("\n"))
            if m and not HEADING_RE.match(line.rstrip("\n")) \
                    and len(m.group(1)) >= args.min_level:
                sid = new_id(taken)
                taken.add(sid)
                line = line.rstrip("\n") + f" [{sid}]\n"
                added += 1
        out.append(line)
    path.write_text("".join(out), encoding="utf-8")
    print(f"assigned {added} ids in {path}")
    return 0


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--registry-root", default="hash-registry",
                    help="folder holding config.json and per-repository registries")
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("update", help="rescan documents and regenerate registries")
    sub.add_parser("check", help="duplicates, ko/en sync, broken refs, stale registry")
    sub.add_parser("new-id", help="print a non-duplicate id")
    p = sub.add_parser("get", help="print define text or section body for an id")
    p.add_argument("id")
    p = sub.add_parser("define", help="register a string, print its id")
    p.add_argument("--repo", required=True)
    p.add_argument("--audience", choices=AUDIENCES, default="agent")
    p.add_argument("--id", default=None)
    p.add_argument("text")
    for name, help_ in (("expand", "replace [[id]] with defined strings"),
                        ("substitute", "replace defined strings with [[id]]")):
        p = sub.add_parser(name, help=help_)
        p.add_argument("file")
        p.add_argument("--write", action="store_true")
    p = sub.add_parser("assign", help="add visible ids to headings lacking them")
    p.add_argument("file")
    p.add_argument("--min-level", type=int, default=2)
    args = ap.parse_args(argv)
    return {"update": cmd_update, "check": cmd_check, "new-id": cmd_new_id,
            "get": cmd_get, "define": cmd_define, "expand": cmd_expand,
            "substitute": cmd_substitute, "assign": cmd_assign}[args.cmd](args)


if __name__ == "__main__":
    raise SystemExit(main())
