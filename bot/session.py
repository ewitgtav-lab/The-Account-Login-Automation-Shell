from __future__ import annotations

import os
from pathlib import Path

from playwright.async_api import Browser, BrowserContext, Page

from .config import BotConfig


async def save_session(context: BrowserContext, state_path: Path | str = "state.json") -> None:
    """
    Persist cookies + localStorage/sessionStorage so the bot can restart
    without re-logging in.
    """
    path = Path(state_path)
    await context.storage_state(path=path.as_posix())


async def load_session(
    browser: Browser,
    config: BotConfig,
) -> BrowserContext:
    """
    Create a new context, loading storage state from disk when available.
    """
    state_path = config.state_path
    if state_path.exists():
        return await browser.new_context(storage_state=state_path.as_posix())
    return await browser.new_context()


async def ensure_logged_in(page: Page, config: BotConfig) -> None:
    """
    Minimal login guard.

    - If `config.logged_in_selector` is provided and already visible, no-op.
    - Otherwise, attempts a login using selectors + env vars:
      BOT_USERNAME, BOT_PASSWORD
    - On success, persists state to `config.state_path`.
    """
    await page.goto(config.base_url, wait_until="domcontentloaded")

    if config.logged_in_selector:
        try:
            await page.wait_for_selector(config.logged_in_selector, timeout=3000)
            return
        except Exception:
            pass

    # If no login selectors were provided, we can't perform an automated login.
    if not (config.username_selector and config.password_selector and config.submit_selector):
        # Allow action-only bots (or bots where login is handled manually).
        return

    username = os.getenv("BOT_USERNAME")
    password = os.getenv("BOT_PASSWORD")
    if not username or not password:
        raise RuntimeError("Missing credentials. Set BOT_USERNAME and BOT_PASSWORD environment variables.")

    await page.locator(config.username_selector).fill(username)
    await page.locator(config.password_selector).fill(password)
    await page.locator(config.submit_selector).click()

    # Give the site time to navigate / set cookies
    await page.wait_for_load_state("networkidle")
    await save_session(page.context, config.state_path)

