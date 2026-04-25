# Client-Ready Packaging Script (Playwright)

## Setup

1. Create a virtualenv (recommended), then install deps:

```bash
pip install -r requirements.txt
python -m playwright install chromium
```

2. (Optional) Provide credentials for automated login:

- `BOT_USERNAME`
- `BOT_PASSWORD`

## Run

Headless (default):

```bash
python main.py --action example_like
```

Headful (watch the bot):

```bash
python main.py --action example_like --headful
```

## Session persistence

Cookies + storage are saved to `state.json`.

- First run: logs in (if configured) and creates `state.json`
- Next runs: reuses `state.json` via `load_session()` without re-login

## Adding new actions

Create a new action class in `bot/actions/` with a `name` and an async `run(page, ctx)` method, then register it in `main.py` in `_build_action()`.

