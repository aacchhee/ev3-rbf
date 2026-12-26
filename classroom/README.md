# Brick Studio classroom

Use Windows or Android first. On one device you can build, write a lesson with
blocks or Python, simulate it, save it as UTF-8 Python and check its EV3 file.
The two editor views share one Python lesson. VS Code uses the
[Python workflow](../STUDIO.md). Its editor stays Python-only.

## Student page

1. [Open the classroom](https://aacchhee.github.io/ev3-rbf/) in its own tab.
   Allow the first online download to finish. Test a reload in airplane mode
   before relying on the cache. A school browser can evict site data.
2. Open **Build guides** and choose Enterprise or Discovery. To prepare for an
   offline class, select **Download guides for offline use** from the catalogue
   and wait for the confirmation. Switch off the EV3
   before checking the cables. The wiring table describes the classroom profile.
   Check your own model and its optional attachments.
3. Return to **Brick Studio** and try **Try an example - Play two tones**. Choose **Run simulation** beside
   the virtual brick, or under **Preview** on a small screen. The virtual brick shows 523 Hz followed by 784 Hz. Listen on an unmuted device.
   The progress bar, light, screen, angles and log follow the simulated timeline.
   Press the same button to stop a long preview. Sensor inputs are set manually.
   See the [plan for a later simulation field](SIMULATION_PLAN.md).
4. Switch between **Blocks** and **Python** inside Brick Studio. Python highlights syntax, suggests indentation and marks spacing problems without rewriting the lesson. **Save code** writes a
   UTF-8 `.py` lesson. **Open code** opens it on another device. In Preview, **Check program**
   builds the EV3 file and lists any problems.
   Both work offline without a brick.

## Connect from Windows

1. Use the wrench tab on the EV3. Under Bluetooth, enable Bluetooth and Visibility.
   Leave iPhone/iPad mode unchecked. Close EV3 Classroom and other clients.
2. Open Windows Settings, Bluetooth & devices. If your brick is already paired,
   "Not connected" between sessions is normal. Otherwise use Add device,
   Bluetooth and choose your EV3. Confirm the pairing on both devices.
   See [LEGO's pairing instructions](https://www.lego.com/cdn/cs/set/assets/blt21a0c5c5ada89a8e/Bluetooth_Support_for_EV3.pdf).
3. In desktop Chrome or Edge, open the classroom directly. If the site asks for
   browser setup, keep the tab open online until **Reload Brick Studio** appears.
   It saves the current lesson in the browser before reloading. Select
   **Connect EV3** (the brick symbol in the top bar) and choose your paired brick or its outgoing Bluetooth COM port.
   Expect a battery percentage. Stop if the selected brick or result is unexpected.
   The operating system or browser may ask for access.

## Connect from Android

1. Use Chrome 138 or later. Enable Bluetooth and Visibility on the EV3 and leave
   iPhone/iPad mode off. Pair the brick in Android's Bluetooth settings. Disconnect
   any other app or computer using the brick.
2. Open the classroom in Chrome. **Connect EV3**, the brick symbol, stays in the top bar.
   If browser setup is still preparing, keep the tab open online. When the
   reload button appears, tap it and then choose **Connect EV3** again.
3. Select your paired brick and allow access if Chrome asks. Check for the battery
   percentage. Choose **Try an example**, **Play two tones**, then **Run on robot**.

After connecting on either platform, each button performs its action immediately. Any program
that **Check program** accepts can run, motors included. Clear the path first, and
press **Back** on the EV3 to stop. **Run on robot** checks the
current program, sends it if missing or different, verifies it and starts it once.
**Send to robot** leaves it ready to run from File Navigation, PyRBF, Lesson.
Both use the same reserved file `PyRBF/Lesson.rbf`. Keep a copy of anything you
want to keep elsewhere. **Run from PC** sends tones one by one without copying a file.
Stay connected. After an interruption check the EV3 before trying again.

## Enterprise and Discovery

Use the chapter buttons, step picker or arrows. Tap a parts list, detail or assembly
to enlarge it. **Full page** opens the original illustrated sheet. Browse with arrows,
page number, slider or thumbnails. Return to the steps on the selected page.
All eight illustrated pages per robot are included. On tablets, the guide toolbar
combines the catalogue, build, projects, language and zoom controls in one row.
The language menu updates the editor, both tabs, chapter titles and step instructions in English,
Norwegian Bokmål, Russian or German. The original illustrations and Python stay unchanged.

Edit the [Quarto lessons](../studio/guides/lessons) once for Windows, Android and the
website. Android opens the published guides in a Custom Tab and Windows opens them
in the default browser. Updates reach both apps as soon as Pages publishes them.
Each `.course`
uses a catalogue ID prefixed with `guide-`. Chapters contain numbered steps with
page and view coordinates. See the [source credits and licence](../studio/guides/lessons/README.md).

## Offline manuals

The [model inventory](../studio/guides/INVENTORY.md) groups 208 profiles under 197 source entries. The 206 guide sections include translated build notes or companion checks. All wiring,
source credits and search ship in the guide catalogue. The [drawing inventory](../studio/guides/lessons/DRAWING-AUDIT.md) links to the originals, assembly instructions and redraws.
The website initially loads catalogue pictures and fetches other illustrations as
needed. **Download guides for offline use** saves the reconstructed guides and their
building pictures in the browser. For additional illustrated EV3Lessons manuals,
use the download control on the individual guide. Check offline access again
after a site update.

Choose a robot by its picture. Use **Back** or **Next** for one step at a time. Select the step count to jump anywhere in the build. **View this stage** shows the entire assembly for that group of steps. Tap a drawing to enlarge it. The picture download includes the step drawings. Follow the classroom port map when wiring your robot.

Triple Torque has 50 steps. Flipper has 49, including the separate remote. For example, step 22 of Triple Torque shows LXF 19.4. The original numbers help teachers compare a detail with the source model. See the [plan for rotating assemblies](SIMULATION_PLAN.md#rotating-a-build).
Other manuals link to the original sources, including PDFs, videos and books.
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
digest. A changed release fails closed. Only the build needs Quarto. The apps include the rendered guides.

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
`/ev3-rbf/` with simulated serial I/O and an offline reload. To publish a revision,
use [Preview Brick Studio](https://github.com/aacchhee/ev3-rbf/actions/workflows/preview.yml)
on `main` and supply its full commit SHA. The manual workflow is the only route to
GitHub Pages and can publish a tested draft before it merges.
Students use the URL directly. They need no GitHub account, local
Python installation or brick. Student files and imported books stay on
the device. The information menu links to the deployed source, licences and changes.

Each web build fetches the latest published
[CTM Assessment](https://github.com/Erasmus-CTM/ctm-assessment) bundle and logs its
SHA-256. The site includes the bundle's source manifest and licences. The build
checks the isolation worker's compatibility before adding a versioned offline
cache. The Studio iframe runs one Pyodide worker with the editor's checked
JSON methods. It parses student lessons as data. Browser serial I/O stays on
the main thread. Only the dedicated worker waits on shared memory. Its
in-memory ev3_dc package contains the pinned Python source for byte encoding
and file transfer, a reduced initializer, a disabled USB import and the licence.

[Web Serial over RFCOMM](https://developer.chrome.com/release-notes/138)
requires a compatible browser, an isolated secure page, local pairing and
user permission. School policy can block it. Desktop Chrome and Edge and
Android Chrome 138+ are bench targets. Safari and Chrome on iPad lack the
required [Web Serial interface](https://github.com/mdn/browser-compat-data/blob/main/api/Serial.json).
The first web preview played a sound lesson on a user-paired EV3. New actions have only offline coverage. Compare the battery, checked chime and
disconnect handling in each browser and native app before classroom use.
Record actual transfer time, tone spacing and the stop result for future
calibration. The practice brick neither models the radio nor measures motors.
