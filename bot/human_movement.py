from __future__ import annotations

import random
import string
import time

from playwright.async_api import Locator, Page


def _sleep_ms(ms: int) -> None:
    time.sleep(ms / 1000)


async def random_scroll(
    page: Page,
    *,
    min_px: int = 150,
    max_px: int = 900,
    min_steps: int = 3,
    max_steps: int = 10,
) -> None:
    """
    Scrolls by a random amount in multiple small steps.
    """
    total = random.randint(min_px, max_px)
    steps = random.randint(min_steps, max_steps)
    step = max(1, total // steps)
    for _ in range(steps):
        await page.mouse.wheel(0, step + random.randint(-5, 20))
        _sleep_ms(random.randint(60, 240))


async def type_like_human(
    element: Locator,
    text: str,
    *,
    min_delay_ms: int = 35,
    max_delay_ms: int = 120,
    occasional_pause_chance: float = 0.06,
) -> None:
    """
    Types text with random per-character delays and occasional short pauses.
    """
    for ch in text:
        await element.type(ch, delay=random.randint(min_delay_ms, max_delay_ms))
        if random.random() < occasional_pause_chance and ch in string.punctuation + " ":
            _sleep_ms(random.randint(120, 450))


async def jitter_mouse(
    page: Page,
    *,
    jitter_radius: int = 40,
    moves: int = 6,
) -> None:
    """
    Small random mouse moves around the current pointer position.
    """
    # Track last position on page, best-effort (no-op if CSP blocks)
    try:
        await page.add_init_script(
            """
            (() => {
              if (window.__mouseTrackerInstalled) return;
              window.__mouseTrackerInstalled = true;
              window.__lastMouseX = 400; window.__lastMouseY = 300;
              window.addEventListener('mousemove', (e) => { window.__lastMouseX = e.clientX; window.__lastMouseY = e.clientY; }, { passive: true });
            })();
            """
        )
    except Exception:
        pass

    pos = await page.evaluate("() => ({ x: window.__lastMouseX ?? 400, y: window.__lastMouseY ?? 300 })")
    base_x = int(pos.get("x", 400))
    base_y = int(pos.get("y", 300))

    for _ in range(moves):
        dx = random.randint(-jitter_radius, jitter_radius)
        dy = random.randint(-jitter_radius, jitter_radius)
        await page.mouse.move(base_x + dx, base_y + dy, steps=random.randint(3, 10))
        _sleep_ms(random.randint(40, 160))

