# AntiTypeW

AntiTypeW is a Python script that uses Selenium to automate typing exercises on [typewriter.at](https://at4.typewriter.at/) in Firefox. It signs in, opens a level from the overview, reads the text drawn on the page, and sends keystrokes to the browser.

Use it only where you have permission to automate exercises.

> [!WARNING]
> On the first run, the password is visible as you type. AntiTypeW saves it in plain text in `antitype.conf` in the current working directory. Keep this file out of Git and out of any archive you share.

## Quick start on Windows

Install Python 3 and Firefox. Open PowerShell in the folder containing `main.py`.

Before the first run, add these lines to the project's `.gitignore`.

```gitignore
antitype.conf
.venv/
__pycache__/
```

Create a virtual environment and install Selenium once.

```powershell
py -3 -m venv .venv
.\.venv\Scripts\python.exe -m pip install selenium
```

Run the script from the same folder each time.

```powershell
.\.venv\Scripts\python.exe .\main.py
```

Enter your username and password when prompted. On later runs, AntiTypeW reads them from `antitype.conf`. To switch accounts, stop the script and delete that file before restarting.

**To stop**, close the Firefox window that AntiTypeW opened. The script runs in a loop and can catch Ctrl+C during typing. Closing Firefox may print a Selenium error in PowerShell.

## How it works

1. The script opens Firefox. `main()` accepts the consent prompt, signs in, and visits the overview.
2. `startLvl()` reads the character count from the German level description. It wraps the browser's canvas `fillText()` method to capture the most recently drawn text.
3. `writeJob()` sends that text one character at a time. It periodically sends an extra character. If an exception occurs during typing, control returns to the overview loop.

## Known limitations

- The page selectors depend on labels such as `Zeichen`, `Start`, and `Übersicht - Home`. A different page language or layout can prevent a level from starting.
- The script splits saved credentials at every `:`. A colon in a username or password can cause sign-in to fail on later runs.
- The typing loop catches all exceptions without logging them. If the browser returns to the overview unexpectedly, the script may have encountered an error before finishing the level.
