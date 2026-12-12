"""Loads the rules in the generated Markdown file and looks them up by ID or keyword."""
import re
from pathlib import Path
from typing import Dict, List

FIELD = re.compile(r"^\*\*(.+?):\*\*\s*(.*)$")


def load_rules(path: Path) -> List[Dict[str, str]]:
    """Every `### [ID: ...]` section, with its fields and the `## ` heading it sits under."""
    rules: List[Dict[str, str]] = []
    category = ""
    for line in path.read_text(encoding="utf-8").splitlines():
        if line.startswith("## "):
            category = line[3:].strip()
        elif line.startswith("### [ID:"):
            rules.append({"id": line[len("### [ID:"):].split("]")[0].strip(), "category": category})
        elif rules and (m := FIELD.match(line)):
            rules[-1][m.group(1).lower()] = m.group(2).strip()
    return rules


def find_by_id(rules: List[Dict[str, str]], rule_id: str) -> List[Dict[str, str]]:
    """The rule with this ID, else those it is a short form of: OWASP_A01 finds OWASP_A01_BROKEN_ACCESS_CONTROL."""
    wanted = rule_id.strip().upper()
    if not wanted:
        return []
    exact = [r for r in rules if r["id"].upper() == wanted]
    return exact or [r for r in rules if r["id"].upper().startswith(wanted + "_")]


def search(rules: List[Dict[str, str]], query: str) -> List[Dict[str, str]]:
    """Rules that contain every word of the query in their ID, category, action or logic."""
    words = query.lower().replace("_", " ").split()
    if not words:
        return []

    def text(r: Dict[str, str]) -> str:
        return " ".join(r.get(k, "") for k in ("id", "category", "action", "logic")).lower().replace("_", " ")

    return [r for r in rules if all(w in text(r) for w in words)]


def overview(rules: List[Dict[str, str]]) -> str:
    counts: Dict[str, int] = {}
    for r in rules:
        counts[r["category"]] = counts.get(r["category"], 0) + 1
    return "\n".join(f"- {name}: {n} rules" for name, n in counts.items())
