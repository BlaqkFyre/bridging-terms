# Bridging Terms — TODO

## Done (v1.0.0, 7 Oct 2026)
- [x] Researched and tested data sources from a browser (CORS): English Wiktionary parse API works; Wikidata lexemes too thin; Free Dictionary API not needed
- [x] Layout B: bottom tabs (Search / Lists / Settings), language chips, pill cards (grey closed, teal open)
- [x] Theme: Auto / Light / Charcoal dark, teal accent
- [x] Search: default language + up to 4 compare languages (remembered on device)
- [x] Results: Meaning, Word history, one card per compare language (script, transliteration, auto respelling, IPA where listed)
- [x] Biblical Hebrew card (Hebrew word + Biblical Hebrew IPA from the word's entry), Ancient/Koine Greek, Latin, Aramaic (incl. Syriac / Jewish Aramaic varieties)
- [x] Clear labels: "Wiktionary" (dictionary-sourced) vs "auto" (machine-generated respelling); says when there's no transliteration instead of guessing
- [x] Save any word to one or more lists (Simple or Compare)
- [x] Simple lists: view, rename, delete, remove items
- [x] Compare lists: 2 / 3 / 4 boxes, Simple (word only) or Details view, words shown left-to-right in one bold line above the boxes, tap a word to lock it in, type a word (saved exactly as typed), unlock, saved combinations
- [x] Export / Import lists (JSON, merge or replace)
- [x] Looked-up words cached on the device for fast reopening
- [x] Manifest + icons for Add to Home Screen; service worker registered (no caching yet)

## Done (v1.1.0, 7 Oct 2026)
- [x] Words in lists are capitalised; words not in Latin script (Hebrew, Greek, Arabic, Japanese, Chinese, Russian…) show their English transliteration first, with the original script underneath
- [x] Words saved without a transliteration (e.g. typed Hebrew) look one up from their Wiktionary entry; Greek/Cyrillic fall back to an auto transliteration marked "auto"
- [x] Each compare box has its own ✕ remove button (removes the word from that box only; the word stays in the list)
- [x] 4-box Simple view no longer breaks words mid-word

## Done (v1.2.0, 8 Oct 2026)
- [x] Fixed: meanings and word history were blank on phones (Wiktionary sends phones a different page layout); old cached results are discarded
- [x] Names work: capitalised words (Luke, Fred) look up the name entry first; lower-case words also show an "As a name" card when one exists
- [x] Second sources: Wikidata (names, people, places, concepts; fills missing languages, marked "Wikidata") and Datamuse (extra English definitions from WordNet, duplicates of Wiktionary removed)
- [x] Bubblegum theme (bright pink/purple, all text ≥ 4.5:1 contrast); theme switch now Auto / Light / Dark / Bubblegum
- [x] Saved combination names use single spaces (old " / " names converted); sentence preview uses single spaces
- [x] "Compare" lists renamed "Bridging" lists

## Done (v1.3.0, 8 Oct 2026)
- [x] Compare up to 8 languages at once (first 4 language cards open, the rest start collapsed with the word shown in the header)

## Done (v1.4.0, 8 Oct 2026)
- [x] Missing English transliterations filled with Wiktionary's transliteration rules (Russian, Greek, Ancient Greek, Arabic with vowel marks, Hindi, Korean, Chinese pinyin and more) — in result cards and in lists, marked "Wiktionary rules"; older "auto" letter-by-letter transliterations upgraded automatically
- [x] Easy-read respelling hidden when it would just repeat the transliteration; Hindi ś now reads "sh"

## Done (v1.5.0, 8 Oct 2026)
- [x] Language pickers (default, compare, Bridging box) in alphabetical order
- [x] Bridging boxes: typed words can be searched before locking — shows meaning, transliteration, respelling and IPA like a searched word; Lock in without searching still saves it as typed
- [x] Safer saving on phones: lists saved to two places on the device (localStorage + IndexedDB backup copy, restored automatically), browser asked to protect the app's storage, look-up caches can no longer fill storage and block list saving (old caches removed, smaller cache, auto-cleared if full)
- [x] Settings shows what's saved on the device and whether storage is protected

## Done (v1.6.0, 8 Oct 2026)
- [x] Search results: for words in other scripts the large word is now the transliteration (e.g. klaíō), with the original script and easy-read respelling underneath (κλαίω · KLEYE-oh); card headings use the transliteration too

## Done (v1.7.0, 8 Oct 2026)
- [x] Right-to-left words (Hebrew, Arabic…) in Simple lists and Bridging boxes now sit at the left edge like other words (they still read right-to-left)
- [x] Name meanings: names show a "Name meaning" card with the meaning/origin sentences from the name's English Wikipedia article (found through Wikidata), plus Wiktionary's name origin; saved names and searched Bridging words keep the meaning

## Done (v1.8.0, 8 Oct 2026)
- [x] Smarter name meanings: if a name comes from another name (Tania → diminutive of Tatiana → derivative of Tatius), the root name's meaning is looked up and shown too (Wiktionary name entries + Wikipedia, up to 2 steps)
- [x] Links open an in-app pop-up preview (Wikipedia summary, Wiktionary meaning, Wikidata description) with an "Open on …" button; on computers hovering a link shows a quick preview

## Done (v1.9.0, 10 Oct 2026)
- [x] Two new custom styles: Periscope (navy, light blue, dark blue-grey) and ArcticSpring (icy blue & spring green)
- [x] Theme split into two header buttons: Mode (Auto / Light / Dark) and Custom styles (Bubblegum / Periscope / ArcticSpring / Off); Settings has both groups

## Done (v1.10.0, 10 Oct 2026)
- [x] After a search every card starts collapsed with a one-line summary: Meaning (part of speech + first definition), Name meaning (easy meaning + origin code, e.g. "man from Lucania · LAT", "lady, princess · HEB", "diminutive of Tatiana (from Tatius) · RUS") and each language (word · script · pronunciation)
- [x] Name meaning card shows the root chain (Tania → Tatiana → Tatius, tap to search), related & derived names (tap to search), and Bible-name meanings from Hitchcock's Bible Names Dictionary (2,619 names, data/bible-names.json, stored in the repo)
- [x] Easy meanings pulled from the quoted glosses in Wiktionary / Wikipedia; Wiktionary preferred

## Done (v1.11.0, 10 Oct 2026)
- [x] Name meaning card has a "Popular meanings on name websites…" button: a pop-up with Behind the Name, The Bump and Nameberry links for the name and its root names (they open over the app; these sites block being shown inside it)

## Done (v1.12.0, 10 Oct 2026)
- [x] Name look-ups also search two out-of-copyright name books on the Internet Archive: Yonge, History of Christian Names (1884, ~8,000 first names, e.g. Luke "light", Constance "firm") and Bardsley, Dictionary of English and Welsh Surnames (1901, ~13,000 surnames, e.g. Marley "from the place Marley (Marley Hill, near Gateshead)"); each book is downloaded once, indexed and kept on the device, so later look-ups are instant and offline
- [x] Every word/name looked up is saved on the device (no 120-word limit) and reopens instantly; new "All search history…" list with filter
- [x] Collapsed language cards show the transliteration in bold (smaller version of the expanded style)

## Done (v1.13.0, 1 Dec 2026)
- [x] Stored names: ~60,000 names in `data/names/` (one small file per letter, loaded when needed), ~11,000 with a short meaning; built by `tools/build_names.py`
- [x] Meanings are short (a word or one sentence each), up to 3, most likely first and in bold; a place a name comes from goes in **Locale**, and the meaning says "place name"
- [x] Name card shows Transliteration · Origin · Meaning · Locale · Original spelling (the export table's column order), with source tags (checked / STEPBible / Wiktionary)
- [x] Hand-checked meanings for 216 common names and surnames (`tools/names_checked.tsv`) win over everything else
- [x] Bible names: STEPBible lexicons (Tyndale House, CC BY 4.0) replace Hitchcock (e.g. Ruth "friendship", not "drunk; satisfied"); Hitchcock, Yonge and Bardsley now only show, marked "old reading", when no modern source has a meaning
- [x] Names with no meaning of their own borrow it from the name they come from (Jaxon → Jackson → "son of Jack"); job surnames (Fletcher "arrow-maker"), place surnames ("lived near a ford"), "son of" surnames
- [x] Saved list words keep a name record (meanings, origin, spelling, transliteration, locale) for export/sharing; import keeps it; import no longer loses the Datamuse/Wikidata source label
- [x] Look-ups saved before this version get the stored-name data when reopened

## Done (v1.14.0, 1 Dec 2026)
- [x] Share / Export button on each list: Print / Save as PDF page (1 names · 2 combinations if any · table: Name, Transliteration, Origin, Meaning, Locale, Original spelling), spreadsheet (CSV, opens in Excel), backup file (JSON) for one list; "Send spreadsheet…" uses the phone's share menu where supported
- [x] Words saved before v1.13 get their name details filled in from the stored names when exported
- [x] "☆ Save name" button on the Name meaning card (saving was only in the Meaning card)
- [x] Meanings written as "literally translated as …" on Wikipedia are now picked up (Eliana: "my God has answered"); the name card shows that live meaning instead of "not recorded"
- [x] Root names with accented letters no longer cut short (Aeli → Aeliāna), also fixed in look-ups saved earlier

## Done (v1.15.0, 1 Dec 2026)
- [x] Live shared lists built (Firebase Cloud Firestore, anonymous sign-in, security rules in `firestore.rules`); switched off until the Firebase web-app settings are added to `FIREBASE_CONFIG`
- [x] Name websites (Behind the Name, The Bump, Nameberry) and "Open on …" links open in one reusable pop-up window on computers (phones: a new page)
- [x] Your notes: "✎ Your note" on the name card and "Add what you found" on the name-websites list; notes show with the other meanings marked ✎ — in the card, in lists, in the printed table and spreadsheet, and in shared lists
- [x] Name meaning panel shows for every name (any word typed with a capital, or with name data), even names no source knows; "Popular meanings on name websites…" is always the last thing in the panel; ✎ Your note and ☆ Save name at the top
- Checked: the name sites can't be read by the app (they don't allow other sites to read or embed them, and their terms don't allow copying), hence the notes

## Done (v1.16.0, 1 Dec 2026) — A + C refresh (design canvas "Bridging Terms — mobile refresh ideas")
- [x] Every part of the app has its own colour (Search teal, Lists indigo, Settings slate in Classic): header band with icon and title, a path on deeper screens (Lists › Baby names) with a back button, filled active tab, main buttons
- [x] Search: search box and Names / Words switch in the Search band; with Names, matching names appear as you type (stored names, works offline) with origin mark, bold meaning, ✎ notes and ☆ save; tapping one opens a quick-look panel (Open full page, Save, Note, Name websites)
- [x] Name page: big name card (origin mark, girl/boy/surname, checked, transliteration · spelling, meanings, tiles Transliteration / Origin / Locale / Original spelling), then "More about this name", "Popular meanings on name websites", dictionary meaning, word history, your languages; fixed action row (Save to a list · Note · Sites)
- [x] Lists: list cards; a list has Names / Combos / Table tabs (Simple lists: Names / Table), name cards in saved order, Export / Share / More, "Add a name" button; saved combinations show their meanings
- [x] Settings: cards for Appearance (Mode, Style, Font), Languages, Your data; sources tucked into "Where the words and meanings come from"
- [x] Three new styles: Sunflower Field (with a row of sunflowers along the bottom), Olive Grove, Midnight Gold — each with its own three section colours (all styles have them)
- [x] Font for names and titles: Space Grotesk, Fraunces or Nunito (body text stays Inter)
- [x] Origin marks: coloured dot + language name (Hebrew/Semitic, Greek, Latin & Romance, English, Germanic, Celtic, Asian, other)
- [x] Notes: shown with just ✎ (no site), and each note can be edited or removed

## Done (v1.17.0, 5 Dec 2026)
- [x] Favourites: ☆/★ on each name in a list (favourites get a coloured border)
- [x] Filter chips in a list's Names tab: All · ★ Favourites · Girl · Boy · origin family (Hebrew, Greek, Latin, English, Germanic, Celtic…), with "x of y shown"
- [x] Drag ⋮⋮ to reorder names (touch, mouse or pen; arrow keys on the handle too); the order is saved, used by the table/export and kept in imports and shared lists
- [x] Favourite combinations: ☆/★ on each saved combination, All / ★ Favourites filter, saved combinations open by default in the Combos tab; favourites marked ★ and listed first in the export; kept in imports and shared lists
- [x] Locale kept short (2–3 words): "Lucania, Italy", "England", "Islay, Scotland" — in checked names, the stored names, and older saved names

## Done (v1.18.0, 5 Dec 2026)
- [x] Live shared lists switched on: Firebase project `bridging-terms` (Firestore, anonymous sign-in, rules from `firestore.rules` published, `blaqkfyre.github.io` authorised)
- [x] Tested between two separate browser windows: join by link; add / remove / rename / favourites / order sync both ways; both editing at once; one side offline then back (nothing lost); same order on every device (dragged order, then by when added); stop sharing on one device keeps that copy; end sharing for everyone deletes the cloud copy and everyone keeps theirs; old links say the list no longer exists; rules refuse browsing lists, bad link codes, wrong owner and words without a list
- [x] Fixed: ending sharing used to empty the other person's copy (the list is now removed before its words, plus a safety check)

## Done (v1.18.1, 6 Dec 2026) — security
- [x] Shared lists and imported backup files are treated as untrusted: every id (letters, digits, - and _ only), link (plain https:// only) and text field is checked and capped before it is stored or shown; ids are also escaped when shown
- [x] `firestore.rules`: list and word ids must be plain codes, links must be https:// — **re-published in the Firebase console** (Firestore → Rules) after this change
- [x] Tested with hostile data written straight to the database and a hostile backup file: no code runs, no javascript: links, hostile text shows as plain words
- [x] Firebase API key restricted to blaqkfyre.github.io and localhost:8765 (Google Cloud → Credentials); GitHub secret-scanning alert is a false positive (Firebase web keys are public by design)

## Done (v1.19.0, 6 Dec 2026) — list menus (design canvas page "List menus")
- [x] A list has 3 menu levels: list actions (Export · Share · More, darker strip), views (Names · Combos · Table, square tabs) and that view's controls below a dashed line
- [x] Tap a name in a list → quick look (Open full page · ★ Favourite · ✎ Note · Name websites · Remove from this list); Remove moved off the name cards
- [x] Combos: one control row — Boxes 2 | 3 | 4 and a Simple ⇄ Details switch
- [x] Table: 2 rows per name — Name | Meaning, then Transliteration | Pronunciation | Original spelling | Origin | Locale; Meaning and Pronunciation line up; short headings on phones; same table in Print/PDF; CSV gains Pronunciation and Favourite columns
- [x] Table: ★/☆ before each name (tap to toggle); all columns the same width, sized to the longest entry (no cut-off text; scrolls sideways on narrow phones); rows the same height
- [x] Notes: a ✎ before the meanings — coloured when the name has your notes, outlined when not (tap to open notes, in the list and table); notes show after the meanings in tinted italics, so the pencil never wraps away from its word
- [x] Pronunciation (IPA) for 5,609 stored names from Wiktionary; older saved names pick it up
- [x] Search: Girl / Boy / Unisex toggles for name suggestions (each can be switched off; at least one stays on)
- [x] Words: type chips (noun, verb, adjective…) on the word page, on saved words and in the table
- [x] Names files are fetched with the app version, so phones get fresh data after each update
- Found: the Internet Archive now redirects to a server that blocks other sites, so the old Yonge (1884) name book can't load (only used as a last-resort "old reading")

## Done (v1.19.1, 6 Dec 2026)
- [x] Every item in a list opens the quick look when tapped — names with or without stored details, words (with their word types) and other-language words; "Open full page" searches in the item's own language; saved words get a "Source ↗" button
- [x] Fixed: in v1.19.0 the ✎ pencil inside list cards was a button inside the card's button, which broke the cards (and their quick look) for most names — the card pencil is now a marker (coloured / outlined); edit notes from the quick look
- [x] ↑ Top button to the right of "+ Add a name" in lists
- [x] Search: the Girl / Boy / Unisex row sits on its own row above the language boxes

## Done (v1.20.0, 6 Dec 2026)
- [x] Pop-up panels (quick look, notes, save…) slide up from just above the bottom tab bar, so Search / Lists / Settings stays visible; tapping a tab closes the panel
- [x] Search: Words mode shows the dictionary meaning first (open), with "✓ Recognised English word" and its types (noun, verb…), then "Also a name" with the name card; Names mode keeps the name card first, followed by the same recognised-word line; words not in the dictionary say so ("— it is a name")
- [x] Table: more room before the star; fills the full width when there's space (equal columns), otherwise equal columns sized to the longest entry and scrolls sideways; long meanings stop at 2 lines (full text on hover / long-press) so rows stay neat

## Next (names & lists)
- [ ] More hand-checked names in batches (next: top 1,000 given names, then common surnames)
- [ ] German Wiktionary names (rich surname origins) translated to English at build time
- [ ] Wikidata "same name in other languages" links (Luke ↔ Λουκᾶς ↔ Lukas ↔ Luca)
- [ ] Japanese/Chinese names: JMnedict + KANJIDIC / CC-CEDICT character meanings
- [ ] Baby-name browsing: filter stored names by origin, meaning word, gender, first letter

## Name & term meaning sources — reference (from Decision Wheel chat, Oct 2026)
Status checked against what's already built and tested in this app.
- [x] Quick view: one-line card summary (name → meaning · origin code), "more" when expanded — done in v1.10 (collapsed pills with summary line)
- [x] Bundle locally, live APIs only for gaps — partly done: Bible names bundled in `data/bible-names.json`; Yonge/Bardsley books cached on the device after first use; every look-up saved for instant reuse
- [ ] Behind the Name — ⚠️ checked Oct 2026: the free API returns only gender, usage and related names, **not meanings** (meaning text isn't licensed for other apps). Limit confirmed: 4,000 requests/day, needs a key (would be visible on GitHub Pages without a small server). Useful later only for: related-name links (API or their CC BY-SA name-synonym download)
- [ ] Wiktionary via Kaikki.org (wiktextract) — tested: blocks direct browser requests (no CORS), so it would need pre-extracting into files in the repo (large; e.g. only names + Bible terms). Note: the app already reads etymology live through Wiktionary's parse API (the REST endpoint alone gives definitions only)
- [ ] Bible terms in depth (public domain / open licence, bundle as JSON): Easton's Bible Dictionary (1897) or Smith's (1863) for depth; Strong's Hebrew/Greek lexicon; STEPBible lexicons (Tyndale House, CC BY). Hitchcock's one-line meanings — done
- [ ] Etymonline — no public API, don't scrape: add a link-out (in-app pop-up "Open on Etymonline") for English words and names
- [ ] Wikidata IDs to tell apart terms/names with the same spelling (e.g. Luke the given name vs Luke the Evangelist) — partly used (picks the given-name item); could show a "Did you mean…" choice when several match
- [x] Skip US SSA baby-name data (popularity only, no meanings) — agreed, not planned

## Next
- [ ] Later: Biblical Hebrew & Koine Greek from Bolls.life (BDB/Thayer, Strong's, phonetic) and STEPBible lexicons (CC BY) — real biblical words + dictionary pronunciation
- [ ] Later (optional): Behind the Name name-synonym file (CC BY-SA, needs a free account to download) for more variant ↔ root links
- [ ] Later (optional): serverless helper (Netlify/Cloudflare) for an AI one-line name summary + shared name library saved to Git
- [ ] Later: Wikipedia cross-language links for names of people/places (e.g. Luke → Λουκάς, لوقا)
- [ ] Later (optional): Sefaria Hebrew/Aramaic dictionary panel; Tatoeba example sentences; MyMemory machine translation (marked "machine")
- [ ] Typed words with no transliteration found (e.g. unpointed Hebrew not on Wiktionary): let me add one by hand
- [x] Published at https://blaqkfyre.github.io/bridging-terms/
- [ ] Live-test v1.2 on Android, iPhone and PC after pushing
- [ ] Offline mode (optional): cache the app shell in sw.js so the app opens with no signal
- [ ] Optional online sync / sign-in so lists follow you between phone and PC (instead of Export / Import)
- [ ] Reorder words in a list / drag boxes
- [ ] Notes field on saved words
- [ ] Respelling refinements per language (feedback from real use)
- [ ] "More translations" expander when a language has more than 4 terms
