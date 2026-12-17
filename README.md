# DeckSync

**Keep every Stream Deck on the same page, or send each deck to its own page.**

DeckSync is a plugin for the Elgato Stream Deck app. Connect two or more Stream Decks to the same computer, and DeckSync keeps their pages in step: turn a page on one deck and the others follow. When you want them apart, a single key or a dial sends each deck to the page you choose.

![DeckSync](marketplace/thumbnail-1920x960.png)

**Free and open source (MIT).** Download `app.decksync.streamDeckPlugin` from the [latest release](https://github.com/BerrisNO/DeckSync/releases/latest) and double-click it. Step-by-step guides are in the [wiki](https://github.com/BerrisNO/DeckSync/wiki).

## Features

- **Follow mode.** Every page in a DeckSync profile carries a page marker. When a page appears on one deck, the other decks jump to the same page. No loops, no polling.
- **Works with any Stream Deck.** Decks with dials get a page dial. Decks without get Page step keys for next and previous, which show the page they lead to.
- **Clear keys.** DeckSync keys are black like any Stream Deck key, with a thin frame that lights up when the decks are in sync. Each shows the page number, an icon and the page name.
- **Page names and icons.** Name your pages and give them icons in the Stream Deck app, and DeckSync shows them on the keys, on the dial and in the page lists. Pages without an icon show their number.
- **Page dial** (Stream Deck +). Turn to pick a page, press to go there, hold and turn to choose the target: all decks or a single one. The touch strip shows where every deck is.
- **Go to page.** One key sends all decks, or each deck, to the page you pick.
- **Page indicator.** A display key that shows which page any deck is on. Pin one and it follows you to every page.
- **Virtual Stream Deck as a remote.** Put DeckSync keys on a virtual deck on your screen and control the physical ones from there.
- **Your colours.** Set your own hex codes for the accent, the frame, the background and the text.
- **Deck names.** Call your decks "Editing" and "Stream" instead of their model names.
- **Zero setup.** DeckSync ships a ready profile for every supported device type and installs it the first time a deck is seen.

## Examples

**Follow mode.** Both decks on page 2. The framed keys are the page markers: page number, icon and name. The lit frame means the decks are in sync, and the strip reads `ALL: Page 2`.

![Every deck on the same page](docs/examples/1-follow.png)

**Split.** Stream Deck + stays on page 2 while the other deck is on page 1. The frames are grey, and the strip lists where every deck is.

![Each deck its own way](docs/examples/2-split.png)

**Page dial.** Turn to pick a page, press to go there. Hold and turn to choose which deck.

![One dial for every page](docs/examples/3-dial.png)

**The dial, step by step.** At rest the strip shows every deck. Turn to pick, press to go, hold and turn to choose the deck.

![The page dial in four steps](docs/examples/4-page-dial.png)

**No dial required.** Page step keys go to the next or previous page and show where they lead.

![Page step keys on decks without a dial](docs/examples/5-no-dial.png)

**Virtual Stream Deck as a remote.** DeckSync keys on a virtual deck control your physical decks.

![Virtual Stream Deck as a remote](docs/examples/6-virtual-remote.png)

## Supported devices

| Device | Keys | Notes |
| --- | --- | --- |
| Stream Deck (MK.2, Scissor Keys, Module 15) | 5 × 3 | |
| Stream Deck Mini | 3 × 2 | |
| Stream Deck XL | 8 × 4 | |
| Stream Deck + | 4 × 2 + 4 dials | Page dial pre-placed on dial 4 of every page |
| Stream Deck Neo | 4 × 2 | |

Requires the Stream Deck app 7.1 or newer on Windows 10+ or macOS 12+.

## How it works

The Stream Deck app does not tell plugins when a page changes, and plugins can only switch a device to profiles bundled with the plugin. DeckSync therefore brings its own profile per device type (`DeckSync 15`, `DeckSync Plus`, …), ten pages each, with a **page marker** in the top-right key of every page. Decks with dials get the page dial; decks without get Previous and Next page keys in the bottom corners.

When a marker becomes visible, DeckSync knows which page that deck is showing and moves the other decks to the same page. Switches that DeckSync itself requested are recognised as echoes and never trigger another switch.

## Installation

DeckSync needs the Stream Deck app 7.1 or newer, on Windows 10 or newer or macOS 12 or newer.

1. Download `app.decksync.streamDeckPlugin` from the [latest release](https://github.com/BerrisNO/DeckSync/releases/latest) on GitHub. It is the same file for Windows and macOS.
2. Double-click the file. The Stream Deck app asks whether to install the plugin; confirm. The DeckSync category appears in the actions list on the right.
3. If the app does not react, make sure it is running, then try again.

To update, download the new release and double-click it the same way.

**After the install**

- Connect your Stream Decks. The first time DeckSync sees a deck, it switches that deck once to its DeckSync profile (`DeckSync 15`, `DeckSync Plus`, …). The app installs that profile with a page marker in the top-right key of every page and, on Stream Deck +, the page dial on dial 4.
- Nothing else changes. Your existing profiles are untouched, and DeckSync only ever switches to its own profiles.

**Uninstall**

Right-click DeckSync in the actions list and choose Uninstall. The DeckSync profiles stay in the app until you delete them yourself.

## Getting started

1. Build your pages inside the DeckSync profiles. Keep the page marker on each page; you can move it to any key.
2. **Name the pages and give them icons.** This is what makes DeckSync readable: in the Stream Deck app, right-click a page number in the page bar of a DeckSync profile and set a name and an icon. The page markers then show the icon with the name underneath, the page dial reads "ALL: Page 3 Stream" instead of just "ALL: Page 3", and the Go to page lists show names. Do it on every deck, since each deck has its own profile and its own page names. Pages without a name or icon show "Page 3" and the page number as icon.
3. Change page on any deck, with the page dial, a Go to page key or the app's own Next/Previous page actions if you add them. The other decks follow.
4. Want a deck on a different page? Use a Go to page key, or the page dial on Stream Deck +.

## Actions

### Page marker
One per page. The key shows the page's name and icon from the Stream Deck app, with "Page 3" in the corner and a frame that lights up when the other decks are on the same page. Setting **This page** is the page number the marker sits on (pre-filled in the DeckSync profiles). **Others go to page** maps pages freely, e.g. page 2 on this deck sends the others to page 4. Pressing a marker forces a resync.

### Page indicator
A display key in the same style as the page marker, placed wherever you like. It shows which page a deck is on: this deck, or another deck chosen in its settings, whose name is then shown at the bottom. Press it to take this deck to the shown page, or, when it shows its own deck, to resync the others.

Tip: add one Page indicator and pin it to its position in the Stream Deck app. It then follows onto every page and shows the correct name, icon and page number for that deck, so one is enough.

### Page step
Next or previous page on an ordinary key, for decks without a dial. The key shows the page it goes to, with that page's name and icon. Settings: direction (Next, Previous, or "Next, hold for previous" to fit both on one key) and what it moves (all decks, this deck only, or the Target key's choice). The DeckSync profiles for decks without dials come with a Previous and a Next key in the bottom corners.

### Go to page
Pick a page for all decks, or a page per connected deck. Pressing the key, dial or touch strip sends each deck to its page, including the deck the key is on. "Unchanged" leaves that deck where it is.

### Page dial (Stream Deck +)
- **Turn**: pick a page (1–10). The touch strip shows its name, nothing is sent yet.
- **Press**: go to that page on the target decks.
- **Hold and turn**: pick the target: ALL → each deck in turn → ALL, in both directions. Holding without turning does nothing.
- **Touch**: go to the page, same as press.

The chosen page and target are shared by all page dials and remembered across restarts.

### Target
A key that switches the same target as the page dial, and shows the current target.

### Deck names
Open the settings of any Page dial or Target key. One text field per connected deck lets you name it. Names are shown on the strip, in Go to page and on indicators.

### Colours
Every DeckSync key is a black key with a thin frame that lights up in the accent colour when the decks are in sync. Open the settings of a Page marker, Page indicator, Page step, Page dial or Target key to set your own hex codes for the accent, the frame, the background and the text. The colours apply to all DeckSync keys and the dial strip.

### Page names
Pages are named in the Stream Deck app, in the DeckSync profile of each deck. DeckSync reads those names from the app's profile files and updates the markers, the dial and the Go to page lists within a second. With target ALL, the dial shows a page name when every deck agrees on it, otherwise "Page 3".

## Virtual Stream Deck as a remote

A Virtual Stream Deck on your screen can drive your physical decks and save keys on them. It needs no DeckSync profile and no page marker: you set it up yourself, in any grid size, with DeckSync's keys.

1. Enable Virtual Stream Deck in the Stream Deck app and create one.
2. Drag DeckSync actions onto it:
   - **Page step** (Previous and Next): moves all decks, or the Target key's choice. The keys show the page they lead to.
   - **Go to page**: one key per page you use often, for all decks or one page per deck.
   - **Page indicator**: shows where a deck is. Pick the deck in its settings.
   - **Target**: choose which deck Page step moves.
3. That is all. The virtual deck itself stays on its own page; it only controls the others.

The same works for any deck you would rather keep out of the sync: put the keys on a profile of your own.

## Folders

Need more keys than a page has? Use the Stream Deck app's own folders. Put a folder on a page and fill it with as many keys and pages as you like. DeckSync syncs at page level, so the other decks stay where they are while you work inside a folder, and if another deck turns the page, this deck leaves the folder and follows. The strip and the frames keep showing the last known page while a deck is inside a folder.

## Tips and limitations

- Follow mode needs a marker on every page. Delete a marker and that page stops announcing itself.
- A deck is only followed while it shows a DeckSync profile. Switch it to another profile and it simply drops out of the sync until it comes back.
- "Go to page" and follow mode can be combined. After a split jump, the next page turn re-aligns the decks.
- Profiles have 10 pages. Jumping to a page that does not exist in a profile is ignored by the Stream Deck app.
- Updating or reinstalling DeckSync never changes the profiles already installed in your app.

## Troubleshooting

DeckSync writes a log in the `logs` folder inside its plugin folder (in the Stream Deck app's plugin directory). Every line starts with `DeckSync:`. At start-up it lists each device with its type and the profile it maps to.

If a deck never received its DeckSync profile, remove the plugin and install it again, or press any Go to page key that targets that deck: the app installs the profile on the first switch.

## Privacy

DeckSync runs entirely on your computer. It makes no network requests and collects no data. Settings (deck names, colours, dial state) are stored by the Stream Deck app. Page names and icons are read from the app's own profile files on your computer.

## Building from source

```bash
npm install
npm run build      # generates profiles/ and bin/
npm run validate
npm run pack       # dist/app.decksync.streamDeckPlugin
npm test           # sandbox tests of the sync logic
```

The GitHub wiki is generated from this README: `python -I tools/build-wiki.py` writes it into `../DeckSync-wiki` (a clone of the wiki repository).

`npm run images` regenerates the plugin icons from `tools/gen-images.py`; the example images come from `tools/gen-promo.py` and `tools/gen-dial-illustration.py` (Python 3 with Pillow).

## Support

Questions and bug reports: https://github.com/BerrisNO/DeckSync/issues

## License

MIT, see [LICENSE](LICENSE).
