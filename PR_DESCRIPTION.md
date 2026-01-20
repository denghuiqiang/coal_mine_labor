PR: feat/alerts-notifications-frontend

Title: feat: alerting, notifications, frontend panel, CORS, CI, tests

Summary:
- Implements an alerting engine and `AlertRule`/`AlertRecord` APIs.
- Adds notification adapters: logger, email (SMTP), DingTalk and WeChat webhook placeholders.
- Adds a scheduler task to evaluate rules and create `AlertRecord` entries.
- Provides a simple frontend alerts panel (SPA) with JWT login, token refresh, and resolve action.
- Enables CORS for frontend development and includes a `send_test_email` management command.
- Adds unit tests covering warning logic and notification sending.
- Adds GitHub Actions CI with caching and split backend/frontend jobs.

How to run locally (recommended):

1. Ensure Python virtualenv is activated and dependencies are installed:

```powershell
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

2. Apply migrations and create a superuser (example):

```powershell
cd coal_mine_labor
python manage.py migrate
$env:DJANGO_SUPERUSER_USERNAME='admin'
$env:DJANGO_SUPERUSER_EMAIL='admin@example.com'
$env:DJANGO_SUPERUSER_PASSWORD='Admin1234'
python manage.py createsuperuser --noinput
```

3. Run tests:

```powershell
cd coal_mine_labor
python manage.py test
```

4. (Optional) Send a test email using the management command (console backend by default):

```powershell
cd coal_mine_labor
python manage.py send_test_email --to ops@example.com --subject "Test" --body "Hello"
```

PR notes:
- If `git` is not available in your environment, run the provided script `scripts/git_commit_and_push.ps1` after installing Git.
- The frontend is in the `frontend/` folder and uses Vite for local dev/build.
