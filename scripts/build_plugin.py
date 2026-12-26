#!/usr/bin/env python3
"""Rebuild the reference files of the Claude plugin from data/lexicon.json.

Usage, from the repository root:  python scripts/build_plugin.py

Writes plugin/skills/belgian-legal-terms/references/index.md and one file per
term in references/entries/. Nothing else in plugin/ is generated: the
manifest, the README, the licence and SKILL.md are edited by hand.
The output depends on data/lexicon.json only, so two runs give the same files.
"""
import json
import pathlib
import shutil

ROOT = pathlib.Path(__file__).resolve().parent.parent
DATA = ROOT / "data" / "lexicon.json"
REFS = ROOT / "plugin" / "skills" / "belgian-legal-terms" / "references"
ENTRIES = REFS / "entries"


def block(text):
    """A field of the lexicon as Markdown paragraphs."""
    return "\n\n".join(p.strip() for p in text.split("\n") if p.strip())


def entry_markdown(e, by_id):
    out = [f"# {e['term_nl']} — {e['term_fr']}", ""]
    out += [f"- Nederlands: {e['term_nl']}",
            f"- Français : {e['term_fr']}",
            f"- Identifier: `{e['id']}`",
            f"- Page (FR): {e['page_fr']}",
            f"- Pagina (NL): {e['page_nl']}",
            f"- First published: {e['first_published']}", ""]
    out += ["## Équivalence (français)", "", block(e["equivalence_fr"]), ""]
    out += ["## Gelijkwaardigheid (Nederlands)", "", block(e["equivalence_nl"]), ""]
    out += ["## Piège de traduction (français)", "", block(e["pitfall_fr"]), ""]
    out += ["## Valkuil bij het vertalen (Nederlands)", "", block(e["pitfall_nl"]), ""]
    out += ["## Voorbeeld / Exemple", "", f"- NL: {e['example_nl']}", f"- FR : {e['example_fr']}", ""]
    out += ["## Bronnen / Sources", ""]
    for n, s in enumerate(e["sources"], 1):
        out += [f"{n}. {s['instrument_nl']} / {s['instrument_fr']}, art. {s['article']}",
                f"   - NL: {s['quote_nl']}",
                f"   - FR : {s['quote_fr']}",
                f"   - Tekst (NL): {s['url_nl']}",
                f"   - Texte (FR) : {s['url_fr']}"]
    out.append("")
    related = [r for r in e.get("related", []) if r in by_id]
    if related:
        out += ["## Zie ook / Voir aussi", ""]
        out += [f"- `{r}`: {by_id[r]['term_nl']} — {by_id[r]['term_fr']}" for r in related]
        out.append("")
    return "\n".join(out)


def main():
    entries = json.loads(DATA.read_text(encoding="utf-8"))
    by_id = {e["id"]: e for e in entries}
    if ENTRIES.exists():
        shutil.rmtree(ENTRIES)
    ENTRIES.mkdir(parents=True)
    for e in entries:
        (ENTRIES / f"{e['id']}.md").write_text(entry_markdown(e, by_id), encoding="utf-8", newline="\n")
    rows = ["# Index of the lexicon", "",
            f"{len(entries)} terms. One file per term: `entries/<identifier>.md`.", "",
            "| Identifier | Nederlands | Français |", "|---|---|---|"]
    rows += [f"| `{e['id']}` | {e['term_nl']} | {e['term_fr']} |" for e in sorted(entries, key=lambda x: x["id"])]
    (REFS / "index.md").write_text("\n".join(rows) + "\n", encoding="utf-8", newline="\n")
    print(f"{len(entries)} entries written to {ENTRIES.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
