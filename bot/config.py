from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class BotConfig:
    # Toggle this to watch the bot during debugging
    headless: bool = True

    # Optional: slows down Playwright actions (milliseconds)
    slow_mo_ms: int = 0

    # Session persistence
    state_path: Path = Path("state.json")

    # Your app entry point (used as a starting URL)
    base_url: str = "https://example.com"

    # If set, used to detect that we are logged in
    logged_in_selector: str | None = None

    # Login selectors (only needed if you implement login flow)
    username_selector: str | None = None
    password_selector: str | None = None
    submit_selector: str | None = None

