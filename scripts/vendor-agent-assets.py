#!/usr/bin/env python3
"""Vendor a curated subset of ECC (OpenCode) and two design skills into this repo at pinned commits.
Usage: python3 -I scripts/vendor-agent-assets.py  (needs git + network; overwrites only the vendored paths)"""
import pathlib, shutil, subprocess, tempfile, re
ROOT = pathlib.Path(__file__).resolve().parent.parent
PINS = {
    "ecc": ("https://github.com/affaan-m/ECC", "c05b2d6614f62f6db0047669aa4eefb223d478f9"),
    "unslop": ("https://github.com/heydamir/unslop", "86c7e48a902b3ebab404a79489efdf16ae068773"),
    "hallmark": ("https://github.com/Nutlope/hallmark", "04977e15f3dfd6ee4b74c887dac3eb52665d6c92"),
}
COMMANDS = ["plan", "tdd", "code-review", "security", "build-fix", "e2e", "verify", "test-coverage", "refactor-clean"]
AGENTS = {"planner": "Plans features and refactors before code is written", "architect": "System design and technical decisions",
          "code-reviewer": "Reviews changes for quality and correctness", "security-reviewer": "Finds vulnerabilities in auth, input and data handling",
          "tdd-guide": "Drives test-first development", "build-error-resolver": "Fixes build and type errors",
          "e2e-runner": "Writes and runs Playwright tests", "database-reviewer": "Reviews PostgreSQL schema, RLS and queries",
          "refactor-cleaner": "Removes dead code"}
READ_ONLY = {"planner", "architect", "code-reviewer", "database-reviewer"}
SKILLS = ["tdd-workflow", "security-review", "coding-standards", "frontend-patterns", "backend-patterns", "e2e-testing",
          "verification-loop", "api-design", "database-migrations", "postgres-patterns", "react-patterns", "react-testing"]

def checkout(name, tmp):
    url, sha = PINS[name]; d = tmp / name
    subprocess.run(["git", "init", "-q", str(d)], check=True)
    subprocess.run(["git", "-C", str(d), "fetch", "-q", "--depth", "1", url, sha], check=True)
    subprocess.run(["git", "-C", str(d), "checkout", "-q", "FETCH_HEAD"], check=True)
    return d

def fresh(dst, src):
    if dst.exists(): shutil.rmtree(dst)
    shutil.copytree(src, dst)

with tempfile.TemporaryDirectory(dir=ROOT / ".local") as t:
    tmp = pathlib.Path(t); ecc = checkout("ecc", tmp); oc = ROOT / ".opencode"
    for sub in ("commands", "agents", "skills"): (oc / sub).mkdir(parents=True, exist_ok=True)
    for c in COMMANDS: shutil.copy(ecc / ".opencode/commands" / f"{c}.md", oc / "commands" / f"{c}.md")
    for a, desc in AGENTS.items():
        deny = "permissions:\n  - action: edit\n    resource: \"*\"\n    effect: deny\n" if a in READ_ONLY else ""
        body = (ecc / ".opencode/prompts/agents" / f"{a}.txt").read_text()
        (oc / "agents" / f"{a}.md").write_text(f"---\ndescription: {desc}\nmode: subagent\n{deny}---\n\n{body}")
    for s in SKILLS: fresh(oc / "skills" / s, ecc / "skills" / s)
    (oc / "licenses").mkdir(exist_ok=True)
    shutil.copy(ecc / "LICENSE", oc / "licenses/ECC-LICENSE")
    for name in ("unslop", "hallmark"):
        src = checkout(name, tmp)
        fresh(oc / "skills" / name, src / "skills" / name)
        shutil.copy(src / "LICENSE", oc / "licenses" / f"{name}-LICENSE")
        dst = oc / "skills" / name
        shutil.rmtree(dst / "scripts/fixtures", ignore_errors=True)
        for f in [*dst.rglob("*.test.mjs"), dst / "scripts/install.mjs", dst / "scripts/install-hook.mjs"]:
            f.unlink(missing_ok=True)  # tests and global installers are not needed here
        link = ROOT / ".claude/skills" / name; link.parent.mkdir(parents=True, exist_ok=True)
        if not link.is_symlink(): link.symlink_to(pathlib.Path("../../.opencode/skills") / name)
print("vendored:", len(COMMANDS), "commands,", len(AGENTS), "agents,", len(SKILLS) + 2, "skills")
