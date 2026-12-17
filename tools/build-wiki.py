# Bygger GitHub-wikien (../DeckSync-wiki, en klone av DeckSync.wiki.git) fra README.md, via build-docs.py.
# Wikien er flat: sidene ligger i roten, lenker uten .md, bilder i images/. Kjør: python -I tools/build-wiki.py
import io, os, re, runpy, shutil, tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), "build-docs.py"))
PUB = os.path.join(tempfile.gettempdir(), "decksync-docs")
OUT = os.path.join(os.path.dirname(ROOT), "DeckSync-wiki")
PAGES = [("Installation", "Installation"), ("Getting-started", "Getting started"), ("Actions", "Actions"), ("Page-dial", "Page dial"),
         ("No-dial", "Decks without a dial"), ("Virtual-Stream-Deck", "Virtual Stream Deck"), ("Colours", "Colours"), ("Folders", "Folders"),
         ("Troubleshooting", "Troubleshooting")]


def write(name, text):
    io.open(os.path.join(OUT, name), "w", encoding="utf-8", newline="\n").write(text.rstrip() + "\n")


for entry in os.listdir(OUT):
    if entry != ".git":
        p = os.path.join(OUT, entry)
        shutil.rmtree(p) if os.path.isdir(p) else os.remove(p)
shutil.copytree(os.path.join(PUB, "docs", "images"), os.path.join(OUT, "images"))

fix_links = lambda s: re.sub(r"\]\((?:docs/)?([A-Za-z-]+)\.md\)", r"](\1)", s).replace("](../README.md)", "](Home)")

home = io.open(os.path.join(PUB, "README.md"), encoding="utf-8").read()
home = fix_links(home).replace("docs/images/", "images/")
home = re.sub(r"^# DeckSync\n+", "", home)  # wikien viser sidetittelen selv
write("Home.md", home)

for name, title in PAGES:
    s = io.open(os.path.join(PUB, "docs", name + ".md"), encoding="utf-8").read()
    s = re.sub(r"^# .*?\n\n.*?\n\n---\n\n", "", s, count=1, flags=re.S)  # tittel + navigasjonslinje: wikien har sidemeny
    write(name + ".md", fix_links(s))

write("_Sidebar.md", "**DeckSync**\n\n- [Home](Home)\n" + "\n".join(f"- [{t}]({n})" for n, t in PAGES) + "\n\n[Report a problem](https://github.com/BerrisNO/DeckSync/issues)")
write("_Footer.md", "DeckSync is free and open source (MIT). © 2026 Berris.")
print("ok", sorted(os.listdir(OUT)))
