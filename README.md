# Sql Global

A website to practice SQL, built step by step with Python (Flask).

Pages: Home, Practice, Discussion, Learn.

## What you need first (one time only)

1. **Python 3.10 or newer**: download from https://www.python.org/downloads/
   - On Windows, tick **"Add Python to PATH"** during installation.
2. **Git**: download from https://git-scm.com/downloads
3. **VS Code** (optional but recommended): https://code.visualstudio.com/

Check that they work by running these in a terminal:

```bash
python --version
git --version
```

## Setup (one time only)

Open a terminal in the folder where you want the project, then run:

```bash
git clone https://github.com/YOUR-USERNAME/Sql-Global.git
cd Sql-Global
python -m venv venv
```

Activate the virtual environment:

- Windows (PowerShell): `venv\Scripts\activate`
- Mac / Linux: `source venv/bin/activate`

You should now see `(venv)` at the start of the terminal line. Then install the requirements:

```bash
pip install -r requirements.txt
```

> If PowerShell says "running scripts is disabled", run this once and try the activate command again:
> `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned`

## Run the website (every time)

1. Open a terminal in the `Sql-Global` folder.
2. Activate the venv (the same command as above).
3. Start the server:

```bash
python app.py
```

4. Open http://127.0.0.1:5000 in your browser.
5. To stop the server, press `Ctrl + C` in the terminal.

## Get the latest changes (every time before you start working)

```bash
git pull
```

If `requirements.txt` changed, also run `pip install -r requirements.txt`.

## Share your own changes

```bash
git add .
git commit -m "Short message about what you changed"
git pull
git push
```

Always run `git pull` before you start and before you push, so your work and your friend's work don't clash.

## Project structure

```
Sql-Global/
├── app.py            # Flask server and page routes
├── requirements.txt  # Python packages
├── static/           # CSS and other static files
└── templates/        # HTML pages (base.html is the shared navbar)
```

## Common problems

| Problem | Fix |
|---|---|
| `No module named flask` | The venv is not active. Activate it, then run `pip install -r requirements.txt`. |
| `TemplateNotFound` | Run `python app.py` from the folder that contains `app.py` and `templates`. |
| `python` is not recognized | Reinstall Python and tick "Add Python to PATH". |
| Page looks old after a change | Press `Ctrl + Shift + R` to refresh without cache. |