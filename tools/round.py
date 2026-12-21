"""One current task in PLAN.md. No dependencies beyond Python 3.9+."""
import hashlib
import json
import os
from pathlib import Path
import re
import sys
from zipfile import ZipFile, ZIP_DEFLATED

PLAN = Path("PLAN.md")
BASE = Path(".base.json")
TASK = re.compile(r"^### \[([ x])\] ([a-z0-9-]+) · (\w+) · (Low|Medium|High) · (.+)$", re.M)
EDIT = re.compile(r"PLAN\.md|(?:work|content)/(?:[a-z0-9_-]+/)*[a-z0-9_-]+\.md|static/figures/[a-z0-9_-]+\.svg")
FIXED = ["Makefile", "README.md", "WORK.md", "STYLE.md", "hugo.toml",
         "tools/round.py", "tools/publish_downloads.py", "static/book.css", "work/example.svg"]
LIMIT = 24 * 1024 * 1024


def check(ok, msg):
    if not ok:
        raise SystemExit(msg)


def read(p):
    return p.read_text(encoding="utf-8")


def tasks(plan):
    found = list(TASK.finditer(plan))
    ids = {t[2] for t in found}
    check(found and len(found) == len(ids) == plan.count("### ["),
          "Check task heading syntax and duplicate IDs in PLAN.md.")
    return found


def card(plan):
    rows = tasks(plan)
    pending = [r for r in rows if r[1] == " "]
    status = f"{len(rows)-len(pending)}/{len(rows)} sessions processed"
    if not pending:
        return status + " · No tasks left."
    t = pending[0]
    block = re.split(r"^#{2,3} ", plan[t.end():], maxsplit=1, flags=re.M)[0].strip()
    upload, prompt = block.split("\n\n", 1)
    if t[3] == "Lit":
        index = read(Path("work/reading.md"))
        match = re.search(r"^## " + re.escape(t[2]) + r"\s*\nUpload: (.+)$", index, re.M)
        if match:
            upload = "Extra: " + match[1]
    shared = re.search(r"^> (.+)$", plan, re.M)[1]
    return (f"{status} · GPT-6.2 {t[4]}\nUpload: project.zip\n{upload}\n\n"
            f"Prompt\n\n{shared}\n\n{t[2]} · {t[3]} · {t[5]}\n\n{prompt}")


def digest(data):
    return hashlib.sha256(data).hexdigest()


def safe(name):
    p = Path(name)
    check(EDIT.fullmatch(name) and not any(q.is_symlink() for q in [p, *p.parents]),
          "Unsafe or unsupported path: " + name)
    return p


def editable():
    result = {"PLAN.md": safe("PLAN.md").read_bytes()}
    for root in ["work", "content", "static/figures"]:
        for p in Path(root).rglob("*"):
            if EDIT.fullmatch(str(p)):
                result[str(p)] = safe(str(p)).read_bytes()
    return result


def pack():
    check(not BASE.exists(), "Run make zip in the local original, outside the session copy.")
    files = editable()
    with ZipFile("project.zip", "w", ZIP_DEFLATED) as z:
        for name in FIXED + sorted(str(p) for p in Path("layouts").rglob("*.html")):
            z.write(name)
        for name, data in files.items():
            z.writestr(name, data)
        z.writestr(str(BASE), json.dumps({k: digest(v) for k, v in files.items()}))
        z.writestr("NEXT.md", card(read(PLAN)) + "\n")


def finish():
    check(BASE.is_file(), "Use the copy extracted from project.zip for make finish.")
    base = json.loads(read(BASE))
    check(digest(PLAN.read_bytes()) == base["PLAN.md"], "Leave PLAN.md unchanged. Use followups.md.")
    plan = read(PLAN)
    current = next((t for t in tasks(plan) if t[1] == " "), None)
    check(current, "Nothing pending.")
    end = re.search(r"^#{2,3} ", plan[current.end():], re.M)
    pos = current.end() + end.start() if end else len(plan)
    extra = Path("followups.md")
    if extra.exists() and read(extra).strip():
        new = read(extra).strip()
        check(new.startswith("### [ ] ") and all(t[1] == " " for t in tasks(new)),
              "Use unchecked task blocks in followups.md.")
        plan = plan[:pos].rstrip() + "\n\n" + new + "\n\n" + plan[pos:]
    plan = plan[:current.start(1)] + "x" + plan[current.end(1):]
    message = card(plan)
    changes = {k: v for k, v in editable().items() if base.get(k) != digest(v)}
    changes["PLAN.md"] = plan.encode()
    with ZipFile("update.zip", "w", ZIP_DEFLATED) as z:
        z.writestr("before.json", json.dumps({k: base.get(k) for k in changes}))
        for k, v in changes.items():
            z.writestr(k, v)
    PLAN.write_bytes(changes["PLAN.md"])
    print("update.zip contains", ", ".join(changes))
    print(message)


def apply():
    check(not BASE.exists(), "Apply to the original project directory.")
    with ZipFile(Path(os.environ["ZIP"]).expanduser()) as z:
        names = z.namelist()
        check(len(names) == len(set(n.casefold() for n in names)) and
              sum(i.file_size for i in z.infolist()) <= LIMIT and "before.json" in names,
              "Expected a small update.zip produced by make finish.")
        before = json.loads(z.read("before.json"))
        check(isinstance(before, dict) and "PLAN.md" in before and
              set(names) == set(before) | {"before.json"}, "Invalid change list.")
        pending = {}
        for name, old in before.items():
            p = safe(name)
            check(not p.exists() or p.is_file(), "Expected file: " + name)
            actual = digest(p.read_bytes()) if p.exists() else None
            check(old == actual, "Stale update or local edit: " + name + ". No changes applied.")
            pending[p] = z.read(name)
            pending[p].decode("utf-8")
    tasks(pending[PLAN].decode())
    for p in sorted(pending, key=lambda p: p == PLAN):
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_bytes(pending[p])
        print("Applied", p)


if __name__ == "__main__":
    action = sys.argv[1]
    if action == "finish":
        finish()
    else:
        if action == "apply":
            apply()
        if action == "zip":
            pack()
        print(card(read(PLAN)))
