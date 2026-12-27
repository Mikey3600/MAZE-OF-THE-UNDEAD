"""Bundled stand-ins for Windows fonts, used only by the browser build."""

from pathlib import Path

import pygame

_DIR = Path(__file__).parent / "fonts"

# Windows font name -> bundled family. Names not listed are reported as missing,
# so each screen falls through to its next choice, as it does on Windows.
_FAMILIES = {
    "georgia": "gelasio",
    "cambria": "gelasio",
    "serif": "gelasio",
    "garamond": "ebgaramond",
    "palatinolinotype": "ebgaramond",
    "segoeui": "selawik",
    "arial": "selawik",
    "sans": "selawik",
    "segoeuisemibold": "selawik",
    "centurygothic": "questrial",
    "consolas": "inconsolata",
}


def _match_font(name, bold=False, italic=False):
    family = _FAMILIES.get(name)
    if family is None:
        return None
    if name == "segoeuisemibold":
        style = "semibold"
    else:
        style = "bold" if bold else "regular"
    path = _DIR / f"{family}-{style}.ttf"
    if not path.exists():
        path = _DIR / f"{family}-regular.ttf"
    return str(path)


def _sys_font(name, size, bold=False, italic=False):
    path = _match_font(name, bold) or _match_font("segoeui", bold)
    font = pygame.font.Font(path, size)
    if bold and path.endswith("-regular.ttf"):
        font.set_bold(True)
    return font


def install() -> None:
    pygame.font.match_font = _match_font
    pygame.font.SysFont = _sys_font
