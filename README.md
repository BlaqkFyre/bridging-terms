# Bridging Terms

A mobile-first word app: look up an English (or other) word, see its meaning and history, compare it in up to eight languages (including Hebrew, Biblical Hebrew, Koine Greek, Latin and Aramaic), and save words to Simple or Bridging lists.

- Runs entirely in the browser — hosted on GitHub Pages, no server.
- Lists are stored on each device; use **Export / Import** to move them between phone and PC.
- **Share live**: a list can be shared by link (Share / Export → Share live). Everyone with the link sees and edits the same list; changes, favourites and order sync between devices, also after being offline. Uses Firebase Cloud Firestore (project `bridging-terms`) with anonymous sign-in; the security rules are in `firestore.rules` (paste into Firebase console → Firestore → Rules → Publish after any change). The Firebase web settings in `index.html` are public by design — access is controlled by the rules, and the API key is restricted to this site (and localhost for testing).
- **Security**: data from shared lists and imported files is untrusted — ids, links and text are checked in the app (`normItem` / `normCombo` / `normList`) and again by `firestore.rules`. Keep the two in step, and re-publish the rules in the console after any change.

## Data & licence
Definitions, etymologies, translations, transliterations and IPA come from [English Wiktionary](https://en.wiktionary.org/), licensed [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Easy-read respellings (e.g. *sha-LOHM*) are machine-generated from Wiktionary's transliteration and are marked **auto** in the app.

Second sources: [Wikidata](https://www.wikidata.org/) (CC0) for names and labels in other languages, and the [Datamuse API](https://www.datamuse.com/api/) for extra English definitions (WordNet).

Bible-name meanings: Hitchcock's Bible Names Dictionary (1869, public domain), via [BibleData](https://github.com/BradyStephenson/bible-data) by Brady Stephenson (CC BY 4.0), stored in `data/bible-names.json`.

Stored names (`data/names/`, ~60,000 names, one file per first letter): short meanings (most likely first), origin, original spelling, transliteration and locale. Built by `tools/build_names.py` from Wiktionary via [Kaikki.org](https://kaikki.org/) (CC BY-SA 4.0) and the [STEPBible](https://github.com/STEPBible/STEPBible-Data) lexicons (Tyndale House, CC BY 4.0); hand-checked meanings for common names are in `tools/names_checked.tsv` and always win.

Old name books (shown only when no modern source has a meaning; public domain, read from the Internet Archive and cached on the device): C. M. Yonge, *History of Christian Names* (1884) and C. W. Bardsley, *A Dictionary of English and Welsh Surnames* (1901).

Live app: https://blaqkfyre.github.io/bridging-terms/

## Files
- `index.html` — the whole app (inline CSS + JS)
- `manifest.webmanifest`, `icons/` — home-screen install
- `sw.js` — service worker (online-only for now)
- `data/bible-names.json` — Hitchcock's Bible-name meanings (2,619 names; fallback only)
- `data/names/` — stored names (see above); rebuild with `python -I tools/build_names.py <kaikki names .jsonl> <TBESH.txt> <TBESG.txt>`
- `tools/names_checked.tsv` — hand-checked short meanings (edit this to correct a name, then rebuild)
- `firestore.rules` — security rules for shared lists (keep in step with the Firebase console)
- `TODO.md` — progress and next steps
