# Brick Studio

A student can start with blocks on an Android tablet, convert the lesson to Python and carry the same file into VS Code. Windows and Android bundle the editor and Python locally. The Python library also works on its own.

**This is an early test version.** The website has run programs on a real EV3 (see [what was tested](#tested-on-a-real-ev3)). Driving a built robot and the Windows and Android apps have not been tested with a real brick yet.

## First lesson

1. [Open the classroom](https://aacchhee.github.io/ev3-rbf/) in Chrome or Edge. **Build guides** includes the interactive Enterprise and Discovery lessons. For native apps, use the [Windows or Android build](https://github.com/aacchhee/ev3-rbf/actions/workflows/studio.yml). On Windows keep the folder together and start `BrickStudio.exe` with WebView2 installed. The Android build is a debug APK for a test tablet. Use a current Android System WebView. A tablet needs no PC service.
2. The first lesson plays two tones. Tap **Simulate** above your program. On a small screen this opens the virtual brick. The log shows 523 Hz at 0.00 s and 784 Hz at 0.25 s. The virtual brick shows the tones and plays them if audio is available. **Check** should report 84 bytes without using the brick.
3. Tap **Python**, change 523 to 600, then tap **Blocks**. The first frequency changes to 600. If a line has no block equivalent, the editor reports the problem and keeps the text.
4. Pick **Try an example → React to a touch sensor**. Under **Virtual brick → Sensor inputs** choose port 1 and set Touch to Pressed. Simulate again. The screen should show Hello! and the log should show a tone. Try Released.
5. **New**, **Open code** and an example each open in their own tab. Tabs appear with the second program. A dot marks changes not saved to a file. Select the open tab again to rename it. **Save code** saves the open tab under its name. **Open code** accepts the exported lesson or supported statements. The last workspace is also saved locally when the device permits it. Clear the local lesson or start fresh between students sharing a tablet.

Save lesson files as UTF-8 and keep them within 40,000 characters. Windows and Android refuse oversized files and invalid UTF-8 before replacing the editor text. If a file is refused, keep the original and use a separate copy to change its encoding or shorten it.

### Work across languages

Choose **English**, **Norsk bokmål**, **Русский** or **Deutsch** in the toolbar or the compact Menu. The choice stays on the device. The left categories, block labels, menus, examples menu, simulation controls, warnings and app prompts change language. The program, variable names, student text, comments and Python keywords stay as written. File and permission dialogs use the operating system language. Python's own message can appear in English below an uncommon problem.

For example, start with English blocks. Convert to Python, put `# min første lyd` above the first beep, select Русский and convert back to blocks. The start block should now read “когда программа запущена”. Save the file from Blocks, switch back to Python, select Deutsch and save again. The two files should match exactly.

Studio saves Python files in UTF-8 with LF line endings. Code stays as the student wrote it, see [what the editor shows](#what-the-editor-shows-and-what-a-file-holds). Comment text stays in the source. A comment can move if a statement is rewritten, removed or split across lines. An orphaned comment goes before the next surviving statement or at file end. Comments are visible in Python and need no extra project file.

Use Python `#` comments for notes. Studio hides Blockly's **Add Comment** and **Disable Block** menu items. If an older workspace has a block note or a disabled block, Studio keeps the workspace and warns before simulation, compilation, playback, saving or conversion. Copy any notes and check the grey blocks before removing them to continue.

Try writing `import turtle`. After a short pause, a **Problems** bar appears under the code with a count. Open it to see each line, what is wrong and what to try. Select a problem to jump to its line. A syntax error is listed alone, because Python cannot read past it. Amber entries keep the program off the robot. In blocks, nothing appears while you build. **Check** makes the EV3 file without a robot and fills this list. **Run on robot** and **Send** check first too, and reuse that file while the program is unchanged. In blocks they outline the block and explain it in one sentence. `studio/problems.py` maps mistakes to codes, and `studio/locales` holds their explanations in all four languages. Conversion leaves your last valid workspace intact. 

**Ask AI** beside a problem explains that one mistake. It uses the AI feedback of [CTM Assessment](https://github.com/Erasmus-CTM/ctm-assessment), with the service, model and key you enter in **AI settings** (the gear beside the globe on the website, in **Menu** in the apps). The key stays in your browser or app. Only a press on **Ask AI** or **Fetch models** contacts the service. **Copy prompt** mode contacts nobody. In blocks, the request contains the words on the blocks and no Python, and the answer points to blocks. Each build takes the newest CTM bundle. Set `CTM_BUNDLE` to a downloaded `ctm-assessment.zip` to build without a network.

You can still edit or save the source directly. Studio does not execute that text. Use VS Code for unrestricted Python and run only trusted files.

### Make things larger

Use the **− 100% +** control for the whole editor. Tap the percentage to reset. The app remembers 100, 125, 150, 175, 200, 250 or 300 percent on this device. On a keyboard use **Ctrl +**, **Ctrl −**, or **Ctrl 0**. System file pickers and Bluetooth dialogs follow device accessibility settings.

- The left category labels, their tap areas, block drawer, program, code, simulator, buttons and log all enlarge. Scroll the category column to reach My Blocks. Use the slider below a wide block drawer to scroll sideways.
- At high zoom or on small screens use **Menu** to reach lesson tools. **Hide block list** hides the left column, and **Show block list** brings it back. Close the preview with **×** or **Esc**.
- Pinch the workspace, or use the separate **− Fit +** buttons to adjust only the block view. **Fit** brings a large program back into view.
- In Python, Tab indents. Press Esc then Tab to leave the editor or Shift+Tab to go back. The status bar announces errors and results. Complete screen reader and keyboard-only block editing have not been established.

## VS Code

Open this checkout in VS Code with the Python extension. In a Windows terminal, create an environment and install the package from the repository root.

```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -e .
```

Select `.venv\Scripts\python.exe` with **Python: Select Interpreter**. The installed library includes the original `Robot`, model modules and Studio lesson API. No Node, Android SDK, WebView or desktop app is needed for Python lessons. Open a saved lesson anywhere using this interpreter.

```python
from studio import classroom, ClassroomRobot


@classroom
def lesson(robot: ClassroomRobot):
    robot.volume(20)
    if robot.pressed(1):
        robot.beep(523, 0.15)
    else:
        robot.beep(330, 0.15)


if __name__ == "__main__":
    lesson.run()
```

### What the editor shows and what a file holds

1. The editor shows only the student's own lines, whether the program starts in blocks or in Python. The frame above (import, `@classroom`, `def lesson` and the last two lines) is never added there.
2. A pasted or opened program that has a frame of its own keeps it.
3. After a visit to the blocks, only lines that were changed there are written anew. Comments, blank lines and quotes stay. If a program can't be kept that way, Studio says so before it switches. [keep.py](studio/keep.py) does this and reads its result again, so the text always means the same as the blocks.
4. **Save code** puts the frame around the program, so that the file also runs here. Brick Studio takes it off when it opens the file.

**Run Python File** executes all top-level code in the file. Use it only for trusted scripts. To read a student's file as a lesson, use **Simulate the current Studio lesson** in Run and Debug from this trusted checkout, or use the installed environment in a terminal.

```powershell
python -I -m studio my_lesson.py
python -I -m studio my_lesson.py --save my_lesson.rbf
```

The first command prints a simulation. The second writes a local file for a compatible lesson. Neither opens a connection. Keep `-I` so Python starts in isolated mode and leaves the working directory and `PYTHONPATH` off its import path. Without isolation, names such as `studio.py`, `random.py`, `robot.py`, `logic.py`, `motion.py` and `sensors.py` can hide installed modules. Python can even load a local `studio.py` before Studio starts. Keep student files outside the installed checkout.

The decorator requires source on disk. To try a timeline in a separate Python script, import a trusted lesson and supply a virtual touch at 0.2 s.

```python
from my_lesson import lesson

print(lesson.simulate({"touch1": [[0, 0], [0.2, 1]]}, seconds=3))
```

A lesson that reads only once at startup will see the initial value. Use a wait or an event to observe the change. Each input accepts a number or time-ordered pairs of seconds and value. Use `touch1`, `angle2`, `gyro_rate2`, `reflection3`, `ambient3`, `color3`, `distance4` (millimetres) or `button0`. Substitute the actual numbered sensor port. Missing values start at zero.

## Block coverage and boundaries

The reference is the 2020 [EV3 Classroom Coding Blocks Visual Overview](https://uploads-ssl.webflow.com/5d45ab770ae4a12ae3df8293/5fb986e6e5e1d8c99373670d_EV3%20Classroom%20Coding%20Blocks%20Visual%20Overview.pdf). The [catalogue](studio/catalog.py) is the definitive list of 118 operations, including convenience blocks. Studio uses its own labels, image symbols and tone presets. It does not include LEGO's media library or import Classroom project archives.

| Palette | Blocks | Offline behavior |
| --- | ---: | --- |
| Motors | 12 | Timed or measured movement, turning to an angle, ports, direction, speed, power, stop settings, encoder reset and readings |
| Movement | 11 | Wheel selection, steering and tank moves, start, stop, speed and braking |
| Display | 8 | Temporary and persistent images, line or coordinate text, lines, dots, clear and status light |
| Sound | 7 | Four local effect presets, timed and continuous tones, note number, stop and volume |
| Events | 11 | Start, sensor and timer edges, conditions, receiving, sending and waiting for messages |
| Control | 9 | Wait, repeats, forever, until, branches and stopping stacks |
| Sensors | 28 | Color, raw color, reflection and calibration, ambient, infrared nearness, remote and beacon, touch, distance, gyro, buttons and timer |
| Operators | 16 | Arithmetic, comparisons, logic, random, strings, rounding and maths |
| Variables | 11 | Variables and one-based list operations |
| My Blocks | Your own | Make a block with named inputs, use it anywhere and give a value back |

Each program starts with one or more event stacks. Use **Events → when program starts** to anchor a new stack. Snap a rounded reporter into a value field. A loose block produces an error instead of disappearing. Choose **My Blocks → Make a block** to name a rainbow block and its inputs. Each input gets a slot of its own, and a rounded reporter to use inside the definition. The pencil on the definition changes the name or the inputs, and every use follows. A block that gives a value back is round.

Both views serialize to the same lesson. A block of your own is a function: `def drive_square(side, speed):` and `drive_square(20, 50)`. Multiple stacks use `with robot.start():` and other event methods. Advanced `@brick_lesson` and model programs still use the original library directly.

### Python that runs on the EV3

[reader.py](studio/reader.py) reads the text without running it. Students can write ordinary beginner Python:

| Part | What works |
| --- | --- |
| Names and maths | `=`, `+=` and the other short forms, `a, b = b, a`, `+ - * / // % **`, `round`, `abs`, `min`, `max`, `sum`, `int`, `math.sqrt`, `math.sin`, `math.pi` and more, `random.randint`, `random.choice` |
| Choices | `if`, `elif`, `else`, `and`, `or`, `not`, `0 < x < 5`, `a if test else b`, `in` |
| Loops | `while` with any condition, `for` over `range`, lists, text in quotation marks, `enumerate`, `zip` and `reversed`, `break`, `continue`, `else` after a loop |
| Functions | `def` with inputs, standard values, named inputs, local names, `global`, and `return` with one or several values or a list. A function takes the same inputs as its My Block. |
| Lists | `[1, 2]`, `x[0]`, `x[-1]`, `x[1:3]`, `[2 * n for n in x if n > 3]`, `append`, `insert`, `pop`, `remove`, `sort`, `reverse`, `extend`, `index`, `count`, `len`, `sorted` |
| Text | `"a" + b`, `str()`, f-strings with formats such as `{x:.1f}` and `{x:02d}` |
| Output and time | `print` writes on the EV3 screen, which scrolls. `time.sleep` waits. |
| Whole files | `import` of `math`, `random` and `time`, `@classroom`, a `main()` function and `if __name__ == "__main__":` |

Some of these have no block: `print`, `break`, `continue`, `**`, `a if test else b`, number formats, a `return` in the middle of a function, and sorting, searching or adding up a list. They run in the simulation and on the EV3. The Blocks view cannot show them, so the lesson stays in Python.

These do not run on the EV3 and are explained in the Problems bar: `class`, dictionaries, sets, lists inside lists, `None` as a value, `try`, `input`, files, functions that call themselves, taking text apart, turning text into a number, and other modules.

A few results differ from Python on a computer. Numbers have about seven digits. Whole decimals print without `.0`. `True` and `False` are 1 and 0. The name in a `for` loop that runs zero rounds gets a value anyway.

The classroom steering block uses −100 for a left spin and +100 for a right spin. The existing Python method uses the opposite sign and twice the magnitude. A block with steering −25, speed 30 and two seconds exports as `robot.drive(2, speed=30, turn=50)`. Tests compare the compiled bytes against the original library.

| Target | What it does |
| --- | --- |
| **Simulate** | Runs all categories with virtual time. A step the virtual brick cannot do is outlined and explained. Estimates motor angle at 10 degrees per second per speed point. Power and speed share this model. No inertia, traction, resistance or real timing guarantee. The default 10 s preview can be extended to 60 s. |
| **Check** | Builds the EV3 file. Every block in the palette compiles. Simple lessons use the existing EV3 compiler. Lessons with several stacks, events, decimals, text, lists, drawing or motors that keep running use [native.py](studio/native.py). |
| **Run on robot** | Checks any program that **Check** accepts, motors included. Uploads if missing or different, verifies the copy, starts it once and reports the step if the brick stops it. A lesson from Studio that is still running is replaced. Any other running program is left alone. A lesson with events or **forever** keeps running after Studio stops watching. |
| **Send to robot** | Checks or replaces the same file without starting it. |
| **Run from PC** | Sends finite tones directly over Bluetooth. On Android this is **Run from tablet**. No file transfer. |

After **Connect EV3** (the brick symbol, which then shows the battery level), the physical buttons act immediately. The first two use
`../prjs/PyRBF/Lesson.rbf` and can overwrite it. **Run from PC** only plays
sounds and waits. Clear the path before running motors, and press **Back** on the EV3 to stop.
Motors have been tested loose on a table, not in a built robot. See the
[connection guide](classroom/README.md#connect-from-windows).

### How long can a loop run?

**Repeat until**, `while` and **forever** run until their condition or the program ends them, like in Python. If the condition never comes true, the loop goes on until someone presses **Back** on the EV3.

In the published EV3 firmware, **Back** stops the program and the menu program then stops all motors. The lesson cannot block it. A test on a real EV3 confirmed it, also for a loop without a pause. The page then says that the program was stopped on the EV3.

The simulator adds 20 ms to each round of a loop that watches a sensor or the timer and has no wait of its own. A loop that only calculates takes no time in the simulation and a few milliseconds on the EV3. The simulator stops after 1,000,000 steps and names the step.

The separate [Python library](README.md) keeps its limit of 100 rounds for `@brick_lesson`. A simple lesson can command at most 100 drives in total.

Two [brick limits](DESIGN.md) can stop a simple lesson even when a preview succeeds. Measured drives have a 10 s deadline, and runtime integer expressions must stay between −32,767 and 32,767.

### How larger lessons run on the EV3

[native.py](studio/native.py) gives each stack its own EV3 thread. One more thread checks event conditions about 100 times a second, and another stops everything when a step fails and shows why. The simulator follows the same rules:

- An event starts its stack when the condition becomes true. It is ignored while that stack is still running. A repeated message starts its receivers again from the top.
- A lesson with events runs until **stop exit program** or the **Back** button. Other lessons end when all stacks have finished. Motors brake, then release after 0.8 s.
- Numbers are 32-bit decimals up to 1,000,000,000, shown with six digits. Dividing by zero or leaving that range stops the lesson with **Arithmetic error**.
- A variable or list holds either numbers or text. Text is cut at 250 characters. The screen font only has English letters, so ø becomes o and Russian is spelled with Latin letters.
- Lists hold up to 1,000 items. My Blocks may call each other but not themselves. Each call is copied into the program, so a long function used in many places makes a larger file.
- The EV3 cannot play below 250 Hz or above 10,000 Hz. The six images are drawn with lines and circles.
- **Hold** brakes like **brake**, because the standard firmware has no command that keeps correcting the position.
- Tones and timed moves can overlap. A new command for a motor replaces the one before, also from another stack.

A simulation that reaches its time limit may still have active events. It always stops virtual outputs. Additional bounds are 2,000 blocks, 24 nested levels, 64 simultaneous stacks, 500 displayed trace events.

Every block has run in the EV3's published firmware source, built for a PC with simulated motors and sensors, and was compared with the simulator. Do not retire Classroom on the basis of these offline checks.

### Tested on a real EV3

On 26 December 2026 these programs were sent from the website to one EV3 with the core set sensors. The motors were loose, not in a robot.

- **Connect EV3** and **Run on robot**, from blocks and from Python
- Tones, `print`, a `for` loop and a function of the student's own
- A `while` loop that waits for the touch sensor
- Motors B and C, one exact rotation forward and back, and stopping
- The **Back** button, also in a loop without a pause
- Gyro angle, colour together with reflected light, distance
- Three stacks at the same time, with a light, a sound and an image

Still untested: driving on the floor, My Blocks made from blocks, and both apps.

If the gyro angle changes while the robot stands still, unplug the gyro sensor and plug it in again without moving the robot.

## Building and reviewing

The four [YAML files](studio/locales) share the sections `groups`, `blocks`, `choices` and `ui`. Keys are stable identifiers. Each block input appears once as `%1`, `%2`, etc. Translators may reorder these placeholders. The [build validator](studio/localize.cjs) checks the key sets and placeholder signatures against [catalog.py](studio/catalog.py) and the English interface strings, then packages local translations and Blockly's messages. To add another language, register its locale in the validator, supply the matching Blockly messages and YAML file, and extend the language tests.

Install Quarto 1.9.35 for the shared [guide build](classroom/README.md). The [app workflow](.github/workflows/studio.yml) stages local Blockly assets and a small Python module allowlist. The desktop package uses pywebview and PyInstaller. Android uses Chaquopy, Java 17, Gradle 8.11.1, SDK 35 and Python 3.11. Building requires downloading dependencies. The staged editor uses local files. Android declares no internet permission and asks for Bluetooth access only on request.

```powershell
python -m pip install -e ".[windows]"
npm.cmd --prefix studio ci --ignore-scripts
npm.cmd --prefix studio run build
npm.cmd --prefix studio test
python -m unittest discover -s tests
python -O -m unittest discover -s tests
python -m studio.windows
```

Run `gradle -p android testDebugUnitTest assembleDebug` with the Android build tools installed after staging. Do not run a connected Android test task on a classroom device. CI creates an isolated Android emulator and checks that it is virtual before launching the instrumented test. CI also runs the packaged Windows executable with `--offline-check`. Regenerate VS Code signatures after catalogue changes with `python -m studio.typegen`.

Review [conversion](studio/language.py), [simulation](studio/machine.py), [compilation](studio/compiler.py), [transport](studio/mobile.py), [Android host](android/src/main/java/org/pyrbf/studio/StudioActivity.java) and [Windows host](studio/windows.py). The Bluetooth adapter depends on pinned ev3_dc internals. Its offline tests use memory frames, including failed read-back and rejected motion. Real pairing, transfer, playback, device compatibility and assistive technology testing are still open.
