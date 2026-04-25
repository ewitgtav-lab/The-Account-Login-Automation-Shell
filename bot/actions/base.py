from __future__ import annotations

from dataclasses import dataclass
from typing import Protocol

from playwright.async_api import Page

from ..human_movement import jitter_mouse, random_scroll, type_like_human


@dataclass(frozen=True)
class ActionContext:
    """
    Helpers are injected here so actions can stay small and swappable.
    """

    random_scroll = staticmethod(random_scroll)
    type_like_human = staticmethod(type_like_human)
    jitter_mouse = staticmethod(jitter_mouse)


class Action(Protocol):
    name: str

    async def run(self, page: Page, ctx: ActionContext) -> None: ...

