# Bygger dokumentasjonssidene (Home, Installation, Actions …) fra README.md og bildene, i en midlertidig mappe.
# build-wiki.py kjører denne og lager GitHub-wikien av resultatet. Kjør: python -I tools/build-wiki.py
import io, os, re, shutil, tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(tempfile.gettempdir(), "decksync-docs")
REPO = "https://github.com/BerrisNO/DeckSync"

readme = io.open(os.path.join(ROOT, "README.md"), encoding="utf-8").read()
parts = re.split(r"\n## ", "\n" + readme)
intro = parts[0]
sec = {p.split("\n", 1)[0].strip(): p.split("\n", 1)[1].strip() for p in parts[1:]}


def write(rel, text):
    path = os.path.join(OUT, rel)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    io.open(path, "w", encoding="utf-8", newline="\n").write(text.rstrip() + "\n")


def nav(current):
    pages = [("Home", "../README.md"), ("Installation", "Installation.md"), ("Getting started", "Getting-started.md"), ("Actions", "Actions.md"),
             ("Page dial", "Page-dial.md"), ("Decks without a dial", "No-dial.md"), ("Virtual Stream Deck", "Virtual-Stream-Deck.md"),
             ("Colours", "Colours.md"), ("Folders", "Folders.md"), ("Troubleshooting", "Troubleshooting.md")]
    return " · ".join(f"**{n}**" if n == current else f"[{n}]({u})" for n, u in pages)


def page(name, title, body):
    write(f"docs/{name}.md", f"# {title}\n\n{nav(title)}\n\n---\n\n{body}\n\n---\n\nQuestions or a bug? Open an issue: {REPO}/issues")


# sett bort gamle filer, behold .git
if os.path.isdir(OUT):
    for entry in os.listdir(OUT):
        if entry == ".git":
            continue
        p = os.path.join(OUT, entry)
        shutil.rmtree(p) if os.path.isdir(p) else os.remove(p)
os.makedirs(os.path.join(OUT, "docs", "images"), exist_ok=True)
for f in sorted(os.listdir(os.path.join(ROOT, "docs", "examples"))):
    shutil.copy(os.path.join(ROOT, "docs", "examples", f), os.path.join(OUT, "docs", "images", f))
shutil.copy(os.path.join(ROOT, "marketplace", "thumbnail-1920x960.png"), os.path.join(OUT, "docs", "images", "decksync.png"))
shutil.copy(os.path.join(ROOT, "marketplace", "app-icon-1024.png"), os.path.join(OUT, "docs", "images", "icon.png"))

img = lambda s, prefix: s.replace("docs/examples/", prefix)
actions = sec["Actions"]
sub = {p.split("\n", 1)[0].strip(): p.split("\n", 1)[1].strip() for p in re.split(r"\n### ", "\n" + actions)[1:]}

# ---- README ----
write("README.md", f"""# DeckSync

**Keep every Stream Deck on the same page, or send each deck to its own page.**

DeckSync is a plugin for the Elgato Stream Deck app. Connect two or more Stream Decks to the same computer, and DeckSync keeps their pages in step: turn a page on one deck and the others follow. When you want them apart, a single key or a dial sends each deck to the page you choose.

![DeckSync](docs/images/decksync.png)

## Get DeckSync

DeckSync is free and open source (MIT). Download `app.decksync.streamDeckPlugin` from the [latest release]({REPO}/releases/latest) and double-click it. The source is in [the repository]({REPO}).

## Documentation

| | |
| --- | --- |
| [Installation](docs/Installation.md) | Install, what happens the first time, uninstall |
| [Getting started](docs/Getting-started.md) | Set up your pages in five minutes, and how the sync works |
| [Actions](docs/Actions.md) | Every DeckSync key and its settings |
| [Page dial](docs/Page-dial.md) | The dial on Stream Deck +, step by step |
| [Decks without a dial](docs/No-dial.md) | Page step keys for Stream Deck, Mini, XL and Neo |
| [Virtual Stream Deck](docs/Virtual-Stream-Deck.md) | Use a deck on your screen as a remote |
| [Colours](docs/Colours.md) | Set your own colours with hex codes |
| [Folders](docs/Folders.md) | More keys per page with the app's folders |
| [Troubleshooting](docs/Troubleshooting.md) | Tips, limitations and what to check |

## Features

{sec["Features"]}

## Examples

{img(sec["Examples"], "docs/images/")}

## Supported devices

{sec["Supported devices"]}

## Support

Questions and bug reports: {REPO}/issues

## Privacy

{sec["Privacy"]}

---

DeckSync is free and open source, under the MIT licence. © 2026 Berris.
""")

# ---- sider ----
install = sec["Installation"]
page("Installation", "Installation", install)

page("Getting-started", "Getting started", f"""{sec["Getting started"]}

## How it works

{sec["How it works"]}

![Every deck on the same page](images/1-follow.png)""")

order = ["Page marker", "Page indicator", "Page step", "Go to page", "Page dial (Stream Deck +)", "Target", "Deck names", "Page names"]
page("Actions", "Actions", "\n\n".join(f"## {k}\n\n{sub[k]}" for k in order if k in sub) + "\n\n![Each deck its own way](images/2-split.png)")

page("Page-dial", "Page dial", f"""The page dial is one dial on Stream Deck + that moves every deck. The DeckSync profile for Stream Deck + has it on dial 4 of every page.

![The page dial in four steps](images/4-page-dial.png)

{sub["Page dial (Stream Deck +)"]}

## What the touch strip shows

- **All decks on the same page:** `ALL: Page 3`, then each deck with its own page name.
- **Decks on different pages:** `PAGES`, then one line per deck: `Deck1: Page 3 Edit`.
- **While you turn:** the page you are about to go to, its name, and the target.
- **While you hold:** `TURN: DECK` and the target you are choosing.

Give your decks names in the dial's settings and they replace Deck1, Deck2 on the strip.

![One dial for every page](images/3-dial.png)""")

page("No-dial", "Decks without a dial", f"""You do not need a Stream Deck + to use DeckSync. On Stream Deck, Mini, XL and Neo, Page step keys do the dial's job.

![Page step keys on decks without a dial](images/5-no-dial.png)

## Page step

{sub["Page step"]}

## Go to page

{sub["Go to page"]}

## Tips

- On a small deck, use "Next, hold for previous" to get both directions on a single key.
- Add a [Page indicator](Actions.md) to see where another deck is.
- A Target key lets Page step move just one deck instead of all of them.""")

page("Virtual-Stream-Deck", "Virtual Stream Deck", sec["Virtual Stream Deck as a remote"] + "\n\n![Virtual Stream Deck as a remote](images/6-virtual-remote.png)")

page("Colours", "Colours", f"""{sub["Colours"]}

| Setting | Default | Used for |
| --- | --- | --- |
| Accent colour | `#26B8A8` | The frame when the decks are in sync, and the header and line on the dial strip |
| Frame colour | `#464A52` | The frame when the decks are not in sync |
| Background | `#0A0B0D` | The key background |
| Text colour | `#FFFFFF` | Page number, name and notes, and the page-number icon |

Both `#FF8800` and `F80` are accepted. An empty or invalid field falls back to the default. Colours are shared by every DeckSync key and remembered across restarts.

Page icons that you set in the Stream Deck app keep their own colours.""")

page("Folders", "Folders", sec["Folders"])

page("Troubleshooting", "Troubleshooting", f"""## Tips and limitations

{sec["Tips and limitations"]}

## If something does not work

{sec["Troubleshooting"]}

## Common questions

**The other deck does not follow.** Check that both decks show their DeckSync profile, and that the page has a page marker. A deck on another profile is left alone.

**A key shows "Page 3" but no name.** Name the page in the Stream Deck app: right-click the page number in the page bar of the DeckSync profile.

**I want different pages on each deck.** Use a Go to page key with a page per deck, or hold and turn the page dial to pick one deck.

**Can I use my existing profiles?** The Stream Deck app only lets a plugin switch to profiles that came with the plugin, so the sync works inside the DeckSync profiles. Copy your keys into them. DeckSync keys such as Page step and Go to page work on any profile.""")

chg = io.open(os.path.join(ROOT, "CHANGELOG.md"), encoding="utf-8").read()
chg = chg.split("## 0.2.0")[0]
write("CHANGELOG.md", chg)
print("ok", OUT, sorted(os.listdir(os.path.join(OUT, "docs"))))
