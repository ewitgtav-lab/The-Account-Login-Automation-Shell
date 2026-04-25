from __future__ import annotations

from playwright.async_api import Page

from .base import ActionContext


class ExampleLikeAction:
    """
    Example stub action.
    Replace selectors/URL with your actual target.
    """

    name = "example_like"

    async def run(self, page: Page, ctx: ActionContext) -> None:
        await page.goto("https://example.com", wait_until="domcontentloaded")
        await ctx.random_scroll(page)
        await ctx.jitter_mouse(page)

        # Replace with your app's "Like" button selector
        like_button = page.locator("text=Like").first
        if await like_button.count() > 0:
            await like_button.click()

