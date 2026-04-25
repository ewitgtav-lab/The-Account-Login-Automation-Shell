from __future__ import annotations

import argparse
import asyncio

from playwright.async_api import async_playwright

from bot.actions import ActionContext, ExampleLikeAction
from bot.config import BotConfig
from bot.session import ensure_logged_in, load_session, save_session


def _build_action(action_name: str):
    # Add new actions here (or build a plugin loader later)
    actions = {
        ExampleLikeAction.name: ExampleLikeAction(),
    }
    if action_name not in actions:
        raise SystemExit(f"Unknown action: {action_name}. Available: {', '.join(sorted(actions.keys()))}")
    return actions[action_name]


async def run(action_name: str, *, headless: bool) -> None:
    config = BotConfig(headless=headless)
    action = _build_action(action_name)

    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=config.headless, slow_mo=config.slow_mo_ms or None)
        context = await load_session(browser, config)
        page = await context.new_page()

        # Login logic is isolated here; actions won't need to care.
        await ensure_logged_in(page, config)

        await action.run(page, ActionContext())

        # Keep session fresh after running actions
        await save_session(context, config.state_path)
        await context.close()
        await browser.close()


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--action", default=ExampleLikeAction.name)
    parser.add_argument("--headful", action="store_true", help="Run with visible browser window")
    args = parser.parse_args()

    asyncio.run(run(args.action, headless=not args.headful))


if __name__ == "__main__":
    main()

