# Copilot Instructions

## Project overview

This is a small FastAPI application for Mergington High School extracurricular activities. It serves a vanilla HTML/CSS/JavaScript UI and an in-process API.

The main runtime flow is:

- `src/app.py` creates the FastAPI app, mounts `src/static/` at `/static`, and redirects `/` to `index.html`.
- `src/app.py` owns the activity data in the module-level `activities` dictionary. Data is reset whenever the server process restarts.
- Teacher credentials come from `src/teachers.json`, with `src/teachers.json.example` as the template. This file is gitignored.
- Login tokens are held in the module-level `auth_tokens` dictionary and are also lost on restart.
- `src/static/app.js` retrieves activities and calls login/signup/unregister endpoints. The bearer token and teacher name are stored in `sessionStorage`.

## Setup and run

Use Python 3.13 in the dev container configuration or an existing virtual environment.

```bash
python -m pip install -r requirements.txt
cp src/teachers.json.example src/teachers.json
```

Edit `src/teachers.json` with local credentials; do not add real or example credentials back to Git.

Run with the repository-root module path:

```bash
python -m uvicorn src.app:app --reload
```

The VS Code launch configuration `Launch Mergington WebApp` runs the same app with reload and uses `.venv/bin/python`. The app is on port 8000 and exposes Swagger UI at `/docs` and ReDoc at `/redoc`.

## Tests

Tests use Python's standard `unittest` framework and are in `tests/test_admin_mode.py`.

Run the complete suite:

```bash
python -m unittest discover -s tests -v
```

Run one test class or test method:

```bash
python -m unittest tests.test_admin_mode.AdminModeTests -v
python -m unittest tests.test_admin_mode.AdminModeTests.test_signup_requires_teacher_login -v
```

There is currently no separate build command, lint configuration, or formatter configuration.

## API and authentication conventions

- `GET /activities` is public.
- `POST /auth/login` accepts a `TeacherLogin` Pydantic model and returns a bearer token.
- `POST /activities/{activity_name}/signup` and `DELETE /activities/{activity_name}/unregister` require `Authorization: Bearer <token>`.
- Keep activity names as dictionary keys; URL names and email query parameters must be URL-encoded in the frontend.
- Preserve the existing JSON error convention: raise `HTTPException(status_code=..., detail=...)`.
- Credentials are read with `hmac.compare_digest`; retain constant-time credential comparison.
- Missing or malformed `src/teachers.json` should remain a 503 response rather than leaking file contents.

## Frontend conventions

- Static assets are under `src/static/` and are served together at `/static`.
- `app.js` renders the activity list and participant controls dynamically after `fetch("/activities")`.
- Teacher-only controls are hidden by `setAdminMode()` and depend on `authToken`; logout must clear both session storage values and refresh the activity view.
- API names and participant emails are interpolated into UI-generated HTML, so continue to use `encodeURIComponent` for URL values and keep user-visible error handling consistent.

## Repository-specific configuration

- `.devcontainer/devcontainer.json` installs requirements and forwards port 8000.
- `.vscode/launch.json` defines the FastAPI/Uvicorn debug configuration.
- `.mcp.json` and `.vscode/mcp.json` configure GitHub MCP and Playwright MCP. Preserve these configurations when changing MCP integration.
- Use the Playwright MCP server for browser-level validation of `http://localhost:8000`, including login, activity signup, and unregister flows.
