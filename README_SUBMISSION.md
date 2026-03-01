Submission instructions

This repository contains the Django project for the Integrative Programming assignment. Follow the steps below to prepare the deliverables for submission.

1) Verify sample data in `db.sqlite3`
- I added a population script: `populate_sample_data.py`.
- Run it locally to (re)populate the DB with 15 sample assets and 5 maintenance logs:

```bash
python populate_sample_data.py
```

- After running you should see output like:
  - "TOTAL ASSETS IN DB: <number>" (>=15 expected)
  - "TOTAL MAINTENANCE LOGS IN DB: <number>" (>=5 expected)

2) Update `requirements.txt` (already present)
- `requirements.txt` currently contains:
  - Django==6.0.2
  - django-simple-history==3.11.0
  - asgiref, sqlparse, tzdata

If you installed additional packages, add them to `requirements.txt` before publishing:

```bash
pip freeze > requirements.txt
```

3) Commit and push to GitHub
- If this project is not yet a Git repo, initialize and commit everything, including `db.sqlite3`.

```bash
# initialize repo (if needed)
git init
git add .
git commit -m "Initial commit with populated sample data"
# create a GitHub repo (via web UI) and then:
# replace <your-remote-url> with the repo HTTPS URL
git remote add origin <your-remote-url>
git branch -M main
git push -u origin main
```

Note: this repository includes `db.sqlite3` on disk. If you prefer to keep it out of VCS usually it's added to `.gitignore`, but your assignment asked that `db.sqlite3` be included.

4) Deliverable to LMS
- Provide the GitHub repository link (public) in the LMS submission.
- Attach the `db.sqlite3` file also if the LMS requires a direct file upload.

5) Quick verification on another machine
- Clone repo and run migrations (if needed) and start server:

```bash
git clone <repo-url>
cd <repo-dir>
python -m venv .venv
# activate venv (Windows PowerShell)
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```


