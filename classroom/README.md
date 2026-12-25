# Brick Studio classroom

Use Windows or Android first. On one device you can build, write a lesson with
blocks or Python, simulate it, save it as UTF-8 Python and check its EV3 file.
The browser also downloads a compiled file with **↓ .rbf**. VS Code uses the
[Python workflow](../STUDIO.md). Its editor stays Python-only.

## Student page

1. [Open the classroom](https://aacchhee.github.io/ev3-rbf/) in Chrome or Edge. Wait for the
   first load and reload once while online. Test a second reload in airplane
   mode before relying on the cache. A school browser can evict site data.
2. **Build guides** searches names, lesson IDs, sensors, kit numbers and FLLCasts
   numbers. **Open picture pack** selects one local `.ev3book` file. Filter by
   offline pictures. Tap a model and choose any attached modules. Numbers in
   the reader count pages including the cover. Printed step numbers can differ.
   Use the arrows, page field, slider or thumbnail grid. The reading view hides
   distractions. Tap the overview in portrait mode to inspect a small detail
   on a wide page. Zoom and the large view also work in landscape.
3. Check the lesson wiring against your own model with the EV3 off.
   These are classroom port choices. Builds can require extra parts. Return
   to **Brick Studio** and start with the two-tone example.
4. **Simulate** uses synthetic inputs. In Preview, **Simulated EV3** rehearses
   a sound upload in memory, verifies the copy and traces the compiled bytes.
   It shows the note sequence. No device discovery or physical motion occurs.
5. Convert between Blocks and Python. Save a `.py` copy before closing.
   Open that file on another device to continue. The separate **Python** tab
   runs CTM notebook cells locally with Shift+Enter. Cells share variables
   and run ordinary Python. They have no Studio device controls.
6. For a supervised sound check, pair the EV3 in system settings with its
   iPhone mode disabled. Choose **Connect EV3** and select the intended paired
   device. Expect a battery reading. **Play on EV3** requires confirmation to
   replace `PyRBF/Lesson.rbf` and starts the verified copy once. If the battery,
   selected device or playback is unexpected, stop and check the brick before
   another attempt. Only simple sound and wait stacks can be sent.

## Enterprise and Discovery

Choose **Build guides** and either of the first two cards. Choose Frame,
Wheels, Front, Sensors or Check. Try a wrong answer and then correct it with
**Check**. The four practice questions use no hardware and keep answers
only while the reader is open. Changing the wiring version keeps your place.
The English lessons, schematics and questions work without a picture pack.
For exact pin positions use **Original PDF** or, with the corresponding local
pack, tap **Page** to jump to a drawing. The PDF link opens the relevant page
in browsers that support page fragments. Native viewers open the source.

Edit the [Quarto lessons](../studio/guides/lessons) once. The shared build
renders both includes to one offline HTML document with CTM Assessment
choice exercises. Each `.course` uses a catalogue ID prefixed with `guide-`.
Each `.chapter` supplies a short `data-tab`, a `data-page` and a heading.
Use unique exercise labels. Windows, Android and the site read the same
`editor/build.html`. A user's local files supply images only.

## Offline manuals

The catalogue groups 208 profiles under 197 source entries. All wiring,
source credits, search and quick help ship in the shared editor. The default
build includes no third-party manuals. The reader stores an imported pack in
this browser profile when storage is available. Keep the file to reopen it.
The original source opens separately, including PDFs, videos and books.
Some [FLLCasts materials](https://www.fllcasts.com/materials/554-suv-competition-box-robot-from-lego-mindstorms-ev3)
require a subscription. Two entries (519 and 557) refer to their index pages.
LXF models need a separate viewer or a teacher's own build images.

For an offline collection, use only material you may copy. Review the
[LEGO terms](https://www.lego.com/en-us/legal/terms-of-use),
[LEGO Education notice](https://education.lego.com/en-us/support/legal-notice/)
and the designer's terms before sharing material. Keep all credits. In
particular, [HOMI3 by Markus Böge](https://ev3lessons.com/RobotDesigns/instructions/HOMI.pdf)
uses [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/).
The collector renders pages to WebP, preserves page order and leaves sources
untouched. It does not log in or extract paid content.

From the repository root with dependencies installed, prepare local PDFs as
`build/manuals/<id>.pdf` or numbered JPEG, PNG or WebP files in
`build/manuals/<id>/`. Pad numbers with zeros. Optionally give individual IDs.
Omit the IDs to process all matching local sources. Only the explicit
`--download` option requests the 50 public PDFs and three public picture sequences when missing.
Check skipped sources and use a new output filename for each edition.

```sh
python -m pip install pypdfium2==5.16.0 Pillow==13.0.0
python -m studio.guides.collect build/class.ev3book enterprise discovery
python -m studio.guides.publish build/class.ev3book build/reader
```

Open `build/reader/build.html` alongside its pictures directory for a
standalone offline copy. The pack and converted pages stay out of git and
CI. Regenerate the metadata with `python -m studio.guides.catalogue` after
editing the profiles or source tables.

## Build and check the site

Use Quarto 1.9.35, Node 22+ and Python 3.12 with the project requirements.
The normal build downloads CTM Assessment 0.13.0 once and checks the archive
digest. A changed release fails closed. Only the build needs Quarto. The apps include the rendered guides and CTM choice controls.

```sh
npm --prefix studio ci --ignore-scripts
npm --prefix classroom ci --ignore-scripts
npm --prefix studio run build
python classroom/build.py
node classroom/test.cjs
python -m http.server 8000 --bind 127.0.0.1 --directory build/quarto/_site
```

The browser test uses installed Edge on Windows. On Linux install Chromium
with `node studio/node_modules/playwright/cli.js install chromium`. Visit
[localhost](http://127.0.0.1:8000/) for local development. The
[workflow](../.github/workflows/classroom.yml) tests the site under
`/ev3-rbf/` with simulated serial I/O and an offline reload. GitHub Pages
serves the tested `build/quarto/_site` over HTTPS. Only the deploy job can
publish. Students use the URL directly. They need no GitHub account, local
Python installation or brick. Imported books and students' answers stay
on the device. The Python tab links to the deployed source revision,
licenses and the ev3_dc changes.

[CTM Assessment](https://github.com/Erasmus-CTM/ctm-assessment) provides the
practice cell, choice check and isolation bootstrap. The static build mirrors
the libraries this page uses, adds a versioned cache and includes CTM's
licence and component receipt. This is a single lesson page, without a full
science package distribution. Arbitrary imports may need other packages.
The Studio iframe runs a separate Pyodide worker with the editor's checked
JSON methods. It parses student lessons as data. Browser serial I/O stays on
the main thread. Only the dedicated worker waits on shared memory. Its
in-memory ev3_dc package contains the pinned Python source for byte encoding
and file transfer, a reduced initializer, a disabled USB import and the licence.

[Web Serial over RFCOMM](https://developer.chrome.com/release-notes/138)
requires a compatible browser, an isolated secure page, local pairing and
user permission. School policy can block it. Desktop Chrome and Edge and
Android Chrome 138+ are bench targets. Safari and Chrome on iPad lack the
required [Web Serial interface](https://github.com/mdn/browser-compat-data/blob/main/api/Serial.json).
No physical upload is claimed. Compare the battery, checked chime and
disconnect handling in each browser and native app before classroom use.
Record actual transfer time, tone spacing and the stop result for future
calibration. The practice brick neither models the radio nor measures motors.
