#!/usr/bin/env python3
"""Accès en ligne de commande aux sources hors ligne Kiwix (fichiers .zim).

Le serveur kiwix-serve est démarré automatiquement au besoin, avec tous les
.zim trouvés dans les dossiers de config.json. Ajouter un .zim dans ces
dossiers suffit : il est pris en compte au prochain appel (redémarrage auto).

Commandes :
  kiwix.py status                       état du serveur et des sources
  kiwix.py start | stop | restart       gestion explicite du serveur
  kiwix.py sources                      liste des sources (livres) servies
  kiwix.py search "requête" [-b LIVRE] [-n 8]   recherche plein texte
  kiwix.py suggest "début de titre" [-b LIVRE] [-n 10]   titres approchants
  kiwix.py read LIVRE "Titre"  |  kiwix.py read /content/LIVRE/chemin
        [--max 12000] [--section MOT] [--toc]  lecture d'un article en texte
"""
import argparse
import html
import json
import os
import re
import string
import subprocess
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from html.parser import HTMLParser
from pathlib import Path

HERE = Path(__file__).resolve().parent
CONFIG = json.loads((HERE / "config.json").read_text(encoding="utf-8"))
STATE_FILE = HERE / ".state.json"
LOG_FILE = HERE / "kiwix-serve.log"
BASE = f"http://{CONFIG['host']}:{CONFIG['port']}"

for stream in (sys.stdout, sys.stderr):
    try:
        stream.reconfigure(encoding="utf-8")
    except Exception:
        pass


def die(msg, code=1):
    print(f"ERREUR : {msg}", file=sys.stderr)
    sys.exit(code)


# --------------------------------------------------------------------------
# Localisation des fichiers (la lettre du disque peut changer d'un PC à l'autre)
# --------------------------------------------------------------------------
def _relocate(p):
    """Si le chemin n'existe pas, essaie le même chemin sur les autres lecteurs."""
    path = Path(p)
    if path.exists():
        return path
    tail = str(path)[2:] if len(str(path)) > 2 and str(path)[1] == ":" else None
    if tail:
        for letter in string.ascii_uppercase:
            cand = Path(f"{letter}:{tail}")
            try:
                if cand.exists():
                    return cand
            except OSError:
                continue
    return None


def serve_exe():
    exe = _relocate(CONFIG["kiwix_serve"])
    if not exe:
        die(f"kiwix-serve.exe introuvable ({CONFIG['kiwix_serve']}). "
            "Mets à jour scripts/config.json.")
    return exe


def find_zims():
    zims = []
    for d in CONFIG["zim_dirs"]:
        root = _relocate(d)
        if root:
            zims += sorted(str(p) for p in root.rglob("*.zim") if p.is_file())
    return zims


def ascii_path(zim):
    """kiwix-serve ne lit pas les chemins accentués sous Windows : on passe par
    une jonction de dossier sans accent (aucune copie, rien n'est déplacé)."""
    if zim.isascii():
        return zim
    src = Path(zim)
    if not src.name.isascii():
        die(f"le nom de fichier « {src.name} » contient des accents : "
            "renomme-le sans accents.")
    links = serve_exe().parent / "liens-zim"
    links.mkdir(exist_ok=True)
    folder = re.sub(r"[^A-Za-z0-9_-]+", "_",
                    src.parent.name.encode("ascii", "ignore").decode()) or "dossier"
    link = links / folder
    n = 1
    while link.exists() and Path(os.path.realpath(link)) != src.parent:
        n += 1
        link = links / f"{folder}{n}"
    if not link.exists():
        r = subprocess.run(["cmd", "/c", "mklink", "/J", str(link), str(src.parent)],
                           capture_output=True)
        if r.returncode:
            die(f"impossible de créer la jonction {link} : "
                + r.stderr.decode("mbcs", "replace"))
    return str(link / src.name)


# --------------------------------------------------------------------------
# Serveur
# --------------------------------------------------------------------------
def http_get(path, timeout=30):
    url = path if path.startswith("http") else BASE + path
    with urllib.request.urlopen(url, timeout=timeout) as r:
        return r.read()


def alive():
    try:
        http_get("/catalog/v2/root.xml", timeout=2)
        return True
    except Exception:
        return False


def load_state():
    try:
        return json.loads(STATE_FILE.read_text(encoding="utf-8"))
    except Exception:
        return {}


def stop():
    st = load_state()
    pid = st.get("pid")
    if pid:
        subprocess.run(["taskkill", "/PID", str(pid), "/F"],
                       capture_output=True)
    # au cas où une instance orpheline tiendrait le port
    if alive():
        subprocess.run(["taskkill", "/IM", "kiwix-serve.exe", "/F"],
                       capture_output=True)
    STATE_FILE.unlink(missing_ok=True)
    for _ in range(20):
        if not alive():
            return
        time.sleep(0.25)


def start(force=False):
    zims = find_zims()
    if not zims:
        die("aucun fichier .zim trouvé dans " + ", ".join(CONFIG["zim_dirs"]))
    st = load_state()
    if alive() and not force and st.get("zims") == zims:
        return False
    if alive():
        stop()
    exe = serve_exe()
    cmd = [str(exe), "-i", CONFIG["host"], "-p", str(CONFIG["port"]),
           "-k", "-z", "-b", *[ascii_path(z) for z in zims]]
    flags = 0
    if os.name == "nt":
        flags = (subprocess.DETACHED_PROCESS | subprocess.CREATE_NEW_PROCESS_GROUP
                 | subprocess.CREATE_NO_WINDOW)
    log = open(LOG_FILE, "w", encoding="utf-8")
    proc = subprocess.Popen(cmd, stdout=log, stderr=subprocess.STDOUT,
                            stdin=subprocess.DEVNULL, creationflags=flags,
                            cwd=str(exe.parent), close_fds=True)
    STATE_FILE.write_text(json.dumps({"pid": proc.pid, "zims": zims},
                                     ensure_ascii=False, indent=1),
                          encoding="utf-8")
    for _ in range(120):  # jusqu'à 30 s (gros ZIM)
        if alive():
            return True
        if proc.poll() is not None:
            die("kiwix-serve s'est arrêté au démarrage. Journal : " + str(LOG_FILE))
        time.sleep(0.25)
    die("kiwix-serve ne répond pas après 30 s. Journal : " + str(LOG_FILE))


def ensure():
    start()


# --------------------------------------------------------------------------
# Catalogue
# --------------------------------------------------------------------------
ATOM = "{http://www.w3.org/2005/Atom}"


def books():
    ensure()
    root = ET.fromstring(http_get("/catalog/v2/entries?count=1000"))
    out = []
    for e in root.iter(ATOM + "entry"):
        def t(tag):
            el = e.find(ATOM + tag)
            return el.text.strip() if el is not None and el.text else ""
        href = ""
        for ln in e.findall(ATOM + "link"):
            if ln.get("type") == "text/html":
                href = ln.get("href", "")
        out.append({
            "name": t("name"), "title": t("title"), "language": t("language"),
            "summary": t("summary"), "date": t("updated")[:10],
            "articles": t("articleCount"),
            "content": href.rsplit("/", 1)[-1] if href else t("name"),
        })
    return out


def resolve_book(name, bl):
    if not name:
        return bl
    n = name.lower()
    hits = [b for b in bl if n in (b["name"].lower(), b["content"].lower())]
    hits = hits or [b for b in bl if n in b["name"].lower()
                    or n in b["title"].lower()]
    if not hits:
        die(f"source « {name} » inconnue. Sources : "
            + ", ".join(b["content"] for b in bl))
    return hits


# --------------------------------------------------------------------------
# Recherche
# --------------------------------------------------------------------------
def strip_tags(s):
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", "", s or ""))).strip()


def search(query, book, n):
    out = []
    for b in resolve_book(book, books()):
        q = urllib.parse.urlencode({"pattern": query, "books.name": b["content"],
                                    "format": "xml", "pageLength": n})
        try:
            root = ET.fromstring(http_get("/search?" + q))
        except urllib.error.HTTPError as e:
            out.append({"book": b["content"], "error": f"HTTP {e.code}"})
            continue
        total = root.find(".//{http://a9.com/-/spec/opensearch/1.1/}totalResults")
        for it in root.iter("item"):
            out.append({
                "book": b["content"],
                "title": strip_tags(it.findtext("title")),
                "path": urllib.parse.unquote(it.findtext("link") or ""),
                "snippet": strip_tags("".join(it.find("description").itertext())
                                      if it.find("description") is not None else "")[:400],
                "words": it.findtext("wordCount"),
            })
        out.append({"book": b["content"], "total": total.text if total is not None else "?"})
    return out


def suggest(term, book, n):
    out = []
    for b in resolve_book(book, books()):
        q = urllib.parse.urlencode({"content": b["content"], "term": term,
                                    "count": n})
        try:
            data = json.loads(http_get("/suggest?" + q))
        except Exception as e:
            out.append({"book": b["content"], "error": str(e)})
            continue
        for d in data:
            if d.get("kind") == "path":
                out.append({"book": b["content"], "title": d.get("value"),
                            "path": f"/content/{b['content']}/{d.get('path')}"})
    return out


# --------------------------------------------------------------------------
# Lecture d'article : HTML → texte lisible (titres en Markdown)
# --------------------------------------------------------------------------
SKIP = {"script", "style", "noscript", "sup", "math", "svg", "button",
        "figure", "audio", "video", "head", "nav"}
SKIP_CLASS = re.compile(r"\b(reference|mw-editsection|navbox|bandeau|metadata|"
                        r"noprint|mw-references|references|printfooter|"
                        r"homonymie|infobox_v\d? ?|mwe-math|thumb|gallery|"
                        r"mw-cite-backlink|toc)\b")
BLOCK = {"p", "div", "li", "tr", "br", "table", "ul", "ol", "dl", "dd", "dt",
         "blockquote", "section", "details", "summary", "caption"}
VOID = {"br", "img", "hr", "meta", "link", "input", "wbr", "source", "col"}


class Text(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.parts, self.stack, self.skip_depth = [], [], 0

    def handle_starttag(self, tag, attrs):
        if tag in VOID:
            if tag == "br" and not self.skip_depth:
                self.parts.append("\n")
            return
        a = dict(attrs)
        skip = (tag in SKIP or SKIP_CLASS.search(a.get("class") or "")
                or a.get("role") == "note" or a.get("id") in ("toc", "references"))
        self.stack.append((tag, bool(skip)))
        if skip:
            self.skip_depth += 1
            return
        if self.skip_depth:
            return
        if re.fullmatch(r"h[1-6]", tag):
            self.parts.append("\n\n" + "#" * int(tag[1]) + " ")
        elif tag == "li":
            self.parts.append("\n- ")
        elif tag in ("td", "th"):
            self.parts.append(" | ")
        elif tag in BLOCK:
            self.parts.append("\n")

    def handle_endtag(self, tag):
        while self.stack:
            t, skip = self.stack.pop()
            if skip:
                self.skip_depth -= 1
            if t == tag:
                break
        if not self.skip_depth and (tag in BLOCK or re.fullmatch(r"h[1-6]", tag)):
            self.parts.append("\n")

    def handle_data(self, data):
        if not self.skip_depth:
            self.parts.append(data)

    def text(self):
        s = "".join(self.parts)
        s = re.sub(r"[ \t ]+", " ", s)
        s = re.sub(r" *\n *", "\n", s)
        s = re.sub(r"\n(\| )", r"\n", s)
        s = re.sub(r"\n{3,}", "\n\n", s)
        return s.strip()


def read(target, title, maxc, section, toc):
    if target.startswith("/content/") or target.startswith("http"):
        path = target
    else:
        b = resolve_book(target, books())[0]
        path = f"/content/{b['content']}/{title.replace(' ', '_')}"
    ensure()
    url_path = urllib.parse.quote(path, safe="/:?=&%")
    try:
        raw = http_get(url_path, timeout=60)
    except urllib.error.HTTPError as e:
        die(f"article introuvable ({e.code}) : {path}. "
            "Utilise `suggest` pour trouver le titre exact.")
    page = raw.decode("utf-8", errors="replace")
    # redirection HTML éventuelle
    m = re.search(r'http-equiv="refresh"[^>]*url=([^"]+)"', page, re.I)
    if m and len(page) < 3000:
        nxt = urllib.parse.urljoin(BASE + path, html.unescape(m.group(1)))
        return read(nxt.replace(BASE, ""), None, maxc, section, toc)
    t = re.search(r"<title>(.*?)</title>", page, re.S)
    body = re.search(r"<body.*?>(.*)</body>", page, re.S)
    p = Text()
    p.feed(body.group(1) if body else page)
    txt = p.text()
    head = f"# {strip_tags(t.group(1)) if t else path}\nSource : {path}\n"
    if toc:
        heads = [l for l in txt.splitlines() if l.startswith("#")]
        print(head + "\n".join(heads))
        return
    if section:
        lines, keep, level = txt.splitlines(), [], None
        for l in lines:
            h = re.match(r"(#+) (.*)", l)
            if h and level is not None and len(h.group(1)) <= level:
                break
            if h and level is None and section.lower() in h.group(2).lower():
                level = len(h.group(1))
            if level is not None:
                keep.append(l)
        if not keep:
            die(f"section « {section} » absente. Essaie --toc.")
        txt = "\n".join(keep)
    total = len(txt)
    if total > maxc:
        txt = txt[:maxc] + (f"\n\n[… tronqué : {maxc} / {total} caractères. "
                            "Relance avec --max plus grand ou --section.]")
    print(head + "\n" + txt)


# --------------------------------------------------------------------------
def main():
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    for c in ("status", "start", "stop", "restart", "sources"):
        sub.add_parser(c)
    s = sub.add_parser("search"); s.add_argument("query")
    s.add_argument("-b", "--book"); s.add_argument("-n", type=int, default=8)
    g = sub.add_parser("suggest"); g.add_argument("term")
    g.add_argument("-b", "--book"); g.add_argument("-n", type=int, default=10)
    r = sub.add_parser("read"); r.add_argument("target"); r.add_argument("title", nargs="?")
    r.add_argument("--max", type=int, default=12000)
    r.add_argument("--section"); r.add_argument("--toc", action="store_true")
    a = ap.parse_args()

    if a.cmd == "stop":
        stop(); print("Serveur arrêté."); return
    if a.cmd in ("start", "restart"):
        started = start(force=a.cmd == "restart")
        print(("Serveur démarré" if started else "Serveur déjà actif") + f" : {BASE}")
        return
    if a.cmd == "status":
        print(f"Serveur : {'actif' if alive() else 'arrêté'} ({BASE})")
        print("ZIM trouvés :"); [print("  " + z) for z in find_zims()]
        return
    if a.cmd == "sources":
        for b in books():
            print(f"- {b['content']} | {b['title']} | langue {b['language']} | "
                  f"{b['articles']} articles | {b['date']}\n  {b['summary']}")
        return
    if a.cmd == "search":
        for h in search(a.query, a.book, a.n):
            if "error" in h:
                print(f"[{h['book']}] erreur : {h['error']}")
            elif "total" in h:
                print(f"[{h['book']}] {h['total']} résultats au total\n")
            else:
                print(f"* {h['title']}  [{h['book']}]\n  {h['path']}\n  {h['snippet']}\n")
        return
    if a.cmd == "suggest":
        for h in suggest(a.term, a.book, a.n):
            print(f"[{h['book']}] erreur : {h['error']}" if "error" in h
                  else f"* {h['title']}  →  {h['path']}")
        return
    if a.cmd == "read":
        if not a.title and not a.target.startswith(("/content/", "http")):
            die("donne LIVRE \"Titre\" ou un chemin /content/…")
        read(a.target, a.title, a.max, a.section, a.toc)


if __name__ == "__main__":
    main()
