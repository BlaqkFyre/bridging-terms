"""Build the stored names files for Bridging Terms (data/names/<letter>.json).

Run from the repo root:
    python -I tools/build_names.py <kaikki-English-by-pos-name.jsonl> <TBESH.txt> <TBESG.txt>

Inputs (download them yourself; they are not kept in the repo):
  * Wiktionary English proper names, extracted by Kaikki.org (CC BY-SA 4.0):
    https://kaikki.org/dictionary/English/pos-name/kaikki.org-dictionary-English-by-pos-name.jsonl
  * STEPBible brief lexicons TBESH (Hebrew) and TBESG (Greek), Tyndale House (CC BY 4.0):
    https://github.com/STEPBible/STEPBible-Data/tree/master/Lexicons

The hand-checked meanings in tools/names_checked.tsv always win over the automatic ones.

Each name entry (short keys keep the files small):
  n   name as written            k   kinds: m / f / u (unisex) / s (surname)
  tr  transliteration to English o   origin language
  m   meanings, most likely first (1-3 short items)
  loc locale, when the name means "from a place"
  sp  original spelling           via  name it comes from (e.g. Tania -> Tatiana)
  ipa pronunciation (Wiktionary)   src sources: c = checked by hand, w = Wiktionary, b = STEPBible
"""
import json, re, sys, os, unicodedata
from collections import defaultdict

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, 'data', 'names')

# Language codes used in Wiktionary etymology templates -> plain origin names
LANG = {
  'la':'Latin','la-lat':'Latin','la-med':'Latin','la-ecc':'Latin','la-vul':'Latin','LL.':'Latin','ML.':'Latin','la-new':'Latin',
  'grc':'Greek','grc-koi':'Greek','grc-att':'Greek','grc-ion':'Greek','el':'Greek','gkm':'Greek',
  'he':'Hebrew','hbo':'Hebrew','arc':'Aramaic','syc':'Aramaic','tmr':'Aramaic','jpa':'Aramaic',
  'ang':'Old English','enm':'English','en':'English','non':'Old Norse','goh':'German','gmh':'German','de':'German','gml':'German','nds':'German','frk':'Germanic','gem':'Germanic','got':'Gothic',
  'fr':'French','fro':'French','frm':'French','xno':'French','it':'Italian','es':'Spanish','osp':'Spanish','pt':'Portuguese','ca':'Catalan','oc':'Occitan','ro':'Romanian',
  'nl':'Dutch','dum':'Dutch','odt':'Dutch','fy':'Frisian','ofs':'Frisian','sv':'Swedish','da':'Danish','no':'Norwegian','nb':'Norwegian','nn':'Norwegian','is':'Icelandic','fo':'Faroese',
  'ga':'Irish','sga':'Irish','mga':'Irish','gd':'Scottish Gaelic','cy':'Welsh','wlm':'Welsh','owl':'Welsh','kw':'Cornish','br':'Breton','cel':'Celtic','gv':'Manx','pgl':'Irish',
  'ru':'Russian','orv':'Russian','uk':'Ukrainian','be':'Belarusian','pl':'Polish','cs':'Czech','sk':'Slovak','sl':'Slovene','hr':'Croatian','sr':'Serbian','sh':'Serbo-Croatian','bg':'Bulgarian','cu':'Slavonic','sla':'Slavic',
  'lt':'Lithuanian','lv':'Latvian','fi':'Finnish','et':'Estonian','hu':'Hungarian','sq':'Albanian','hy':'Armenian','ka':'Georgian','eu':'Basque',
  'ar':'Arabic','fa':'Persian','pal':'Persian','peo':'Persian','tr':'Turkish','ota':'Turkish','ku':'Kurdish','ur':'Urdu',
  'sa':'Sanskrit','hi':'Hindi','pi':'Pali','bn':'Bengali','ta':'Tamil','te':'Telugu','pa':'Punjabi','mr':'Marathi','gu':'Gujarati',
  'ja':'Japanese','zh':'Chinese','cmn':'Chinese','yue':'Chinese','ko':'Korean','vi':'Vietnamese','th':'Thai',
  'egy':'Egyptian','cop':'Coptic','akk':'Akkadian','phn':'Phoenician','sux':'Sumerian','ett':'Etruscan','xum':'Umbrian','osc':'Oscan',
  'haw':'Hawaiian','mi':'Maori','sw':'Swahili','yo':'Yoruba','ig':'Igbo','zu':'Zulu','am':'Amharic','gez':'Ge\'ez',
  'nv':'Navajo','yi':'Yiddish','lad':'Ladino','ht':'Haitian Creole',
}
ETY_TEMPLATES = {'der','inh','bor','lbor','uder','ubor','m','mention','l','link','der+','inh+','bor+','obor','slbor','cal','calque','learned borrowing','derived','inherited','borrowed','etyl'}
KIND_CATS = [('English male given names','m'),('English female given names','f'),('English unisex given names','u'),('English surnames','s')]
NON_LATIN = re.compile(r'[^\u0000-ɏḀ-ỿ̀-ͯ\s\'’-]')

def key(name):
    """Lower case, accents removed (Élodie -> elodie) - the app looks names up the same way."""
    return ''.join(c for c in unicodedata.normalize('NFD', name.lower()) if unicodedata.category(c) != 'Mn')

def clean(s):
    return re.sub(r'\s+', ' ', (s or '')).strip()

def plain_tr(t):
    """Readable transliteration: drop scholarly marks a reader can't say (Loukâs -> Loukas)."""
    t = unicodedata.normalize('NFD', t)
    t = ''.join(c for c in t if unicodedata.category(c) != 'Mn')
    t = t.replace('ʾ', "'").replace('ʿ', "'").replace('ʼ', "'").replace('ə', 'e').replace('ŝ', 's')
    t = unicodedata.normalize('NFC', t)
    return t[:1].upper() + t[1:]

def tpl_parts(t):
    """(lang code, word, transliteration, gloss) from one etymology template."""
    a = t.get('args', {})
    name = t.get('name', '')
    if name in ('m','mention','l','link'):
        lang, word, alt, gloss = a.get('1',''), a.get('2',''), a.get('3',''), a.get('4','') or a.get('t','') or a.get('gloss','')
    else:
        lang, word, alt, gloss = a.get('2',''), a.get('3',''), a.get('4',''), a.get('5','') or a.get('t','') or a.get('gloss','')
    tr = a.get('tr', '')
    exp = t.get('expansion', '')
    if not tr:
        m = re.search(r'\(([^()“”"]+?)(?:,|\))', exp)          # "Koine Greek Λουκᾶς (Loukâs)"
        if m and NON_LATIN.search(word or '') and not NON_LATIN.search(m.group(1)): tr = m.group(1)
    if not gloss:
        m = re.search(r'“([^”]{1,80})”', exp)
        if m: gloss = m.group(1)
    word = (alt or word).strip()
    return lang, word, tr.strip(), clean(gloss)

VIA_RE = re.compile(r"\b(diminutive|variant(?: spelling)?|short form|pet form|feminine form|masculine form|form|clipping|anglici[sz]ation|equivalent)\s+(?:of|to)\s+(?:the\s+)?(?:(?:male|female|unisex)\s+)?(?:given\s+names?\s+)?(?:(?:English|Russian|Irish|Welsh|Hebrew|Greek|Latin|French|German|Italian|Spanish)\s+)?([A-Z][a-zà-ÿ'’]+)")

def surname_meaning(word, glosses, ety):
    m = re.search(r'occupation(?:al)?(?: surname)?,?\s+(?:for|of|from the (?:noun|profession of|profession))\s*(?:of\s+)?\s+(?:an?\s+)?([a-z][a-z -]{2,30}?)(?:[,.;]|\s+or\b|$)', glosses + ' ' + ety)
    if m:
        q = re.search(r'“([^”]{2,30})”', ety)
        return q.group(1) if q and 'occupation' in ety else m.group(1).strip()
    m = re.search(r'topographic surname[^.]*?for someone who (lived (?:on|near|by|at|in) [^.,;]{2,40})', glosses)
    if m: return m.group(1)
    if re.search(r'patronymic', glosses + ety) and word.endswith('son') and len(word) > 5:
        m = re.search(r'\b([A-Z][a-z]+)\W*\+\W*-?son\b', ety)
        if m: return 'son of ' + m.group(1)
    return ''

def short_gloss(g, name=''):
    g = re.sub(r'\s*\([^)]*\)', '', g).strip(' .;,')
    if name and g.lower().startswith(name.lower() + ';'): g = g[len(name) + 1:].strip()
    return g if 0 < len(g) <= 60 else ''

def from_wiktionary(path):
    out = {}
    with open(path, encoding='utf8') as f:
        for line in f:
            try: j = json.loads(line)
            except Exception: continue
            if j.get('lang') != 'English': continue
            word = j.get('word', '')
            if not re.fullmatch(r"[A-ZÀ-Þ][a-zà-ÿ'’-]{1,24}", word): continue
            cats = set()
            senses = j.get('senses', [])
            for s in senses:
                for c in s.get('categories', []): cats.add(c if isinstance(c, str) else c.get('name', ''))
            kinds = [k for c, k in KIND_CATS if c in cats]
            if not kinds: continue
            e = out.get(key(word))
            if e is None:
                e = out[key(word)] = {'n': word, 'k': [], 'm': [], 'src': ['w']}
            for k in kinds:
                if k not in e['k']: e['k'].append(k)
            # pronunciation (IPA), the first one Wiktionary lists (usually UK / Received Pronunciation)
            if 'ipa' not in e:
                for snd in j.get('sounds', []):
                    ipa = (snd.get('ipa') or '').strip()
                    if re.fullmatch(r"[/\[][^<>\"]{1,40}[/\]]", ipa):
                        e['ipa'] = ipa; break
            # where the name comes from (Tania -> Tatiana)
            glosses = ' '.join(' '.join(s.get('glosses', [])) for s in senses[:4])
            ety = j.get('etymology_text', '') or ''
            if 'via' not in e:
                m = VIA_RE.search(glosses) or VIA_RE.search(ety)
                if m and m.group(2).lower() != word.lower():
                    e['via'] = m.group(2); e['rel'] = m.group(1).lower()
            if not e.get('o'):
                m = re.search(r'given name from (?:the )?([A-Z][a-z]+(?: [A-Z][a-z]+)?)', glosses)
                if m and m.group(1) in LANG.values(): e['o'] = m.group(1)
            if not e['m']:
                gm = surname_meaning(word, glosses, ety)
                if gm: e['m'] = [gm]
            # origin: the first language change along the "From X, from Y" chain of the first sentence
            if e.get('sp'): continue
            first = re.split(r'(?<=[.;])\s', ety, maxsplit=1)[0]
            chain = []
            for t in j.get('etymology_templates', []):
                if t.get('name') not in ETY_TEMPLATES: continue
                lang, w, tr, gl = tpl_parts(t)
                if not lang or lang.endswith('-pro') or '-pro-' in lang or lang == 'en': continue
                if w and w != '-' and w not in first and t.get('expansion', '') not in first: continue
                chain.append((lang, w if w != '-' else '', tr, gl))
            if not chain: continue
            # walk while each step is "from" the next in a new language; stop at "perhaps/possibly" or compounds
            pick = chain[0]
            for nxt in chain[1:]:
                if LANG.get(nxt[0]) and LANG.get(nxt[0]) != LANG.get(pick[0]) and not re.search(r'perhaps|possibly|probably|\+', first.split(nxt[1] or '\0')[0][-60:] if nxt[1] else ''):
                    pick = nxt
                else: break
            lang, w, tr, gl = pick
            if lang in LANG and not e.get('o'): e['o'] = LANG[lang]
            if w and w.lower() != word.lower(): e['sp'] = w
            if tr: e['tr'] = plain_tr(tr)
            gl = short_gloss(gl, word) or next((short_gloss(c[3], word) for c in chain if short_gloss(c[3], word)), '')
            if not gl:
                m = re.search(r'“([^”]{2,50})”', first)
                if m: gl = short_gloss(m.group(1))
            if not gl:
                m = re.search(r'meaning\s+[“"]([^”"]{2,40})[”"](?:\s+or\s+[“"]([^”"]{2,40})[”"])?', ety)
                if m: gl = m.group(1); e['m2'] = m.group(2) or ''
            if gl and not e['m']: e['m'] = [gl] + ([e.pop('m2')] if e.get('m2') else [])
            e.pop('m2', None)
            # surnames from places: "habitational surname from X"
            m = re.search(r'(?:habitational|toponymic)[^.]*?\bfrom\s+(?:the\s+)?(?:place\s+(?:name\s+)?|village\s+|town\s+)?([A-Z][\w’\'-]+(?:\s+[A-Z][\w’\'-]+)?)', ety + ' ' + ' '.join(' '.join(s.get('glosses', [])) for s in senses))
            if m: e['loc'] = m.group(1)
    return out

def stepbible_tr(t):
    t = t.strip()
    t = re.sub(r'(?<=[aeiou])\.(?=[aeiou])', "'", t)   # mi.kha.el -> mikha'el
    t = t.replace('.', '')
    return t[:1].upper() + t[1:]

def from_stepbible(heb, grk):
    out = {}
    heb_by_strong = {}
    for path, is_heb in ((heb, True), (grk, False)):
        with open(path, encoding='utf8') as f:
            for line in f:
                c = line.rstrip('\n').split('\t')
                if len(c) < 8 or not re.match(r'N:N-[MF]-P', c[5]): continue
                name = c[6].strip()
                if not re.fullmatch(r"[A-Z][a-z'-]{1,24}", name): continue
                m = re.search(r'§\s*[^=<]+?=\s*"([^"]+)"', c[7])
                meaning = m.group(1).strip() if m else ''
                if is_heb: heb_by_strong.setdefault(c[0].strip()[:5], (c[3], c[4], meaning))
                elif not meaning:
                    link = re.match(r'(H\d{4})', c[2].strip())
                    if link and link.group(1) in heb_by_strong:
                        meaning = heb_by_strong[link.group(1)][2]
                k = key(name)
                if k in out and out[k]['m']: continue
                out[k] = {'n': name, 'k': ['m' if '-M-' in c[5] else 'f'], 'o': 'Hebrew' if is_heb else 'Greek',
                          'sp': c[3].strip(), 'tr': stepbible_tr(c[4]) if is_heb else plain_tr(c[4].strip()),
                          'm': [meaning] if meaning else [], 'src': ['b']}
    return out

def load_checked():
    """tools/names_checked.tsv: name, kinds, transliteration, origin, meanings (a; b; c), locale, original spelling"""
    out = {}
    path = os.path.join(ROOT, 'tools', 'names_checked.tsv')
    if not os.path.exists(path): return out
    with open(path, encoding='utf8') as f:
        for line in f:
            if not line.strip() or line.startswith('#'): continue
            c = (line.rstrip('\n').split('\t') + [''] * 7)[:7]
            name, kinds, tr, origin, meanings, loc, sp = (x.strip() for x in c)
            e = {'n': name, 'k': [k for k in kinds.split(',') if k], 'm': [m.strip() for m in meanings.split(';') if m.strip()], 'src': ['c']}
            if tr: e['tr'] = tr
            if origin: e['o'] = origin
            if loc: e['loc'] = loc
            if sp: e['sp'] = sp
            out[key(name)] = e
    return out

def merge(*layers):
    """Later layers fill gaps; the checked layer (last) replaces what it states."""
    out = {}
    for i, layer in enumerate(layers):
        checked = i == len(layers) - 1
        for k, e in layer.items():
            cur = out.get(k)
            if cur is None: out[k] = dict(e); continue
            for f, v in e.items():
                if f == 'src': cur['src'] = sorted(set(cur.get('src', [])) | set(v)); continue
                if f == 'k': cur['k'] = list(dict.fromkeys(cur.get('k', []) + v)) if not checked else v; continue
                if checked and v: cur[f] = v
                elif not cur.get(f) and v: cur[f] = v
    return out

def main():
    wk = from_wiktionary(sys.argv[1]) if len(sys.argv) > 1 else {}
    sb = from_stepbible(sys.argv[2], sys.argv[3]) if len(sys.argv) > 3 else {}
    ck = load_checked()
    # Bible meanings (modern lexicon) beat Wiktionary's automatic ones for Bible names; checked beats both
    allnames = merge(wk, sb, ck)
    for k, e in allnames.items():
        if 'b' in e.get('src', []) and k in sb and sb[k]['m'] and 'c' not in e['src']:
            e['m'] = sb[k]['m'] + [m for m in e.get('m', []) if m.lower() != sb[k]['m'][0].lower()][:1]
        e['m'] = e.get('m', [])[:3]
        if not e['m']: e.pop('m')
    for e in allnames.values():
        if e.get('sp'): e['sp'] = re.sub(r'[֑-ֽ֯]', '', e['sp'])
    # names with no meaning of their own borrow the meaning of the name they come from (Jaxon -> Jackson -> son of Jack)
    for _ in range(2):
        for k, e in allnames.items():
            r = allnames.get(key(e.get('via') or ''))
            if not e.get('m') and r and r.get('m'):
                rm = r['m'][0]
                e['m'] = [rm if '(from ' in rm else rm + ' (from ' + r['n'] + ')']
                for f in ('o', 'sp', 'tr', 'loc'):
                    if not e.get(f) and r.get(f): e[f] = r[f]
    by_letter = defaultdict(dict)
    for k, e in sorted(allnames.items()):
        first = k[0]
        by_letter[first if 'a' <= first <= 'z' else '_'][k] = e
    os.makedirs(OUT, exist_ok=True)
    total = 0
    for letter, names in by_letter.items():
        with open(os.path.join(OUT, letter + '.json'), 'w', encoding='utf8') as f:
            json.dump({'names': names}, f, ensure_ascii=False, separators=(',', ':'))
        total += len(names)
    with open(os.path.join(OUT, 'index.json'), 'w', encoding='utf8') as f:
        json.dump({'_sources': 'Wiktionary via Kaikki.org (CC BY-SA 4.0); STEPBible TBESH/TBESG, Tyndale House (CC BY 4.0); meanings checked by hand for common names',
                   'letters': sorted(by_letter), 'count': total,
                   'withMeaning': sum(1 for e in allnames.values() if e.get('m'))}, f, ensure_ascii=False)
    print(total, 'names;', sum(1 for e in allnames.values() if e.get('m')), 'with a meaning;', len(ck), 'checked by hand')

if __name__ == '__main__':
    main()
