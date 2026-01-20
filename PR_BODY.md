Title: feat: alerting, notifications, frontend panel, CORS, CI, tests

Summary
-------
This PR adds an alerting engine and supporting features for the labor-management system:

- Backend: `AlertRule` and `AlertRecord` models, serializers and viewsets; scheduler task to evaluate rules and create alert records; notification adapters (logger, SMTP email, DingTalk and WeChat webhook placeholders).
- Frontend: a minimal alerts panel SPA under `frontend/` with JWT login, token refresh, alert list, and a Resolve action that marks alerts resolved via the API.
- DevOps: CORS enabled for frontend development, `send_test_email` management command, and GitHub Actions CI with caching and split backend/frontend jobs.
- Tests: unit tests covering alert generation and notification sending (see `apps/warning/tests*.py`).

How to test locally
-------------------
1. Activate virtualenv and install deps:

```powershell
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

2. Run migrations and create a superuser:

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
python manage.py test
```

4. Run the dev server and frontend (optional):

```powershell
python manage.py runserver
# in another shell (frontend dev):
cd frontend
npm install
npm run dev
```

Notes for reviewers
-------------------
- Backend changes are in `apps/warning/` (models, tasks, notifications, serializers, views, tests).
- Frontend quick preview is available in `templates/alerts_panel.html` and the SPA in `frontend/`.
- SMTP currently uses Django's `EMAIL_BACKEND` (console by default). Update `config/settings.py` for production SMTP credentials.
- DingTalk/WeChat adapters are simple webhook POST placeholders; production signing/token handling is not implemented here.

Migration impact
----------------
- New migrations were added for the `warning` app. Running `python manage.py migrate` will apply them.

Checklist
---------
- [x] Ran tests locally
- [x] Added basic unit tests for alert logic and notifications
- [x] Frontend panel implemented for quick review
- [ ] Add production notification signing/token handling (future)

GitHub PR link
---------------
Create the PR using:

https://github.com/denghuiqiang/coal_mine_labor/pull/new/feat/alerts-notifications-frontend
