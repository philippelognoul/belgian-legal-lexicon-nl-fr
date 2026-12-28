# Belgian legal lexicon, Dutch-French

Fifty Dutch terms of Belgian court procedure, deeds, property law and company law with their French equivalent, each one tied to the article of law where both language versions use it.

This plugin for Claude holds one skill, `belgian-legal-terms`. Ask for a term in French, in Dutch or in English: Claude looks it up in the lexicon and answers with the equivalent, the provision quoted in both languages, the usual translation pitfall and a sample sentence. A term the lexicon does not hold is reported as absent: the skill does not make up an equivalent.

## Examples

| Ask | Claude answers from the lexicon |
|---|---|
| Quel est l’équivalent français de « betekening » en droit belge ? | signification, with Articles 32 and 1051 of the Judicial Code quoted in Dutch and in French, and the difference with “kennisgeving” (notification) |
| Wat is de Franse term voor « kort geding »? | référé, with Articles 584 and 1039 of the Judicial Code |
| How do you say “dagvaarding” in French in Belgian law, and which article fixes it? | citation, with Articles 700 and 702 of the Judicial Code |

## What is inside

| Path | Content |
|---|---|
| `skills/belgian-legal-terms/SKILL.md` | The instructions Claude follows |
| `skills/belgian-legal-terms/references/index.md` | The 50 terms, Dutch and French |
| `skills/belgian-legal-terms/references/entries/` | One file per term: equivalence, pitfall, sample sentence, quoted provisions and links |

The reference files are generated from `data/lexicon.json` of this repository by `scripts/build_plugin.py`. They hold version 1.5 of the lexicon, of 28 December 2026: 50 terms and 99 references to official Belgian texts.

## Limits

The entries cover Belgian law only: Dutch legal terms used in the Netherlands often carry another meaning. Legislation changes: check the current version before relying on a quotation. The lexicon is a translation aid and gives no legal advice.

## Data

The plugin holds instructions and reference files only. It collects no data, calls no service and needs no account.

## Author, licence and citation

Author: Philippe Lognoul, translator since 1992 ([bysaro.com](https://bysaro.com), [ORCID 0009-0000-3951-5667](https://orcid.org/0009-0000-3951-5667)).
Human-readable version: [bysaro.be/lexique](https://bysaro.be/lexique/) (French) and [bysaro.be/nl/lexicon](https://bysaro.be/nl/lexicon/) (Dutch).

Lexicon entries: [Creative Commons Attribution 4.0 International](https://creativecommons.org/licenses/by/4.0/). The quoted provisions come from the official texts linked in each entry.

Please cite: Philippe Lognoul, *Belgian legal lexicon, Dutch-French*, version 1.5, 2026, Zenodo, https://doi.org/10.5281/zenodo.24416443.

Questions and corrections: philippe.lognoul@bysaro.com

## Français

Cinquante termes néerlandais de la procédure, des actes, du droit des biens et du droit des sociétés belges, avec leur équivalent français. Chaque équivalence s’appuie sur l’article de loi où les deux versions linguistiques emploient le terme. Chaque entrée cite la disposition dans les deux langues, signale l’erreur de traduction courante et donne une phrase d’exemple en néerlandais et en français.

Les textes ont été lus sur Justel, la base de législation consolidée du SPF Justice, les 3, 10, 17, 21 et 25 novembre 2026. Le lexique porte sur le seul droit belge. Il aide à traduire et ne donne aucun conseil juridique. Réutilisation libre sous licence CC BY 4.0, avec mention de l’auteur.

Ce plug-in pour Claude contient une compétence, `belgian-legal-terms`. Demandez un terme en français, en néerlandais ou en anglais : Claude le cherche dans le lexique et répond par l’équivalent, la disposition citée dans les deux langues, l’erreur de traduction courante et une phrase d’exemple. Un terme absent du lexique est signalé comme tel : la compétence n’invente pas d’équivalent.

Le plug-in ne contient que des instructions et des fiches. Il ne collecte aucune donnée et n’appelle aucun service.

## Nederlands

Vijftig Nederlandse termen uit het Belgische procesrecht, het aktenrecht, het goederenrecht en het vennootschapsrecht, met hun Franse equivalent. Elke gelijkwaardigheid steunt op het wetsartikel waarin beide taalversies de term gebruiken. Elke ingang citeert de bepaling in beide talen, wijst op de gebruikelijke vertaalfout en geeft een voorbeeldzin in het Nederlands en in het Frans.

De teksten zijn geraadpleegd op Justel, de databank met geconsolideerde wetgeving van de FOD Justitie, op 3, 10, 17, 21 en 25 november 2026. Het lexicon behandelt alleen Belgisch recht. Het is een hulpmiddel bij het vertalen en geeft geen juridisch advies. Vrij hergebruik onder de licentie CC BY 4.0, met naamsvermelding.

Deze plug-in voor Claude bevat één skill, `belgian-legal-terms`. Vraag een term in het Nederlands, in het Frans of in het Engels: Claude zoekt hem op in het lexicon en antwoordt met het equivalent, de bepaling in beide talen, de gebruikelijke vertaalfout en een voorbeeldzin. Een term die niet in het lexicon staat, wordt als ontbrekend gemeld: de skill verzint geen equivalent.

De plug-in bevat alleen instructies en fiches. Hij verzamelt geen gegevens en roept geen enkele dienst aan.
