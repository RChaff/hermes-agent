"""Apple/iOS platform adapter shim.

Thin re-export of the `hermes_apple_platform` pip package, which carries the
real adapter logic. Install both in the same venv:

    uv pip install -e ~/code/hermes-agent-fork       # this fork
    uv pip install -e ~/code/shinra-companion/plugin/hermes_apple_platform

Target location in the fork:
    gateway/platforms/apple.py
"""

from __future__ import annotations

from hermes_apple_platform.adapter import AppleAdapter, check_apple_requirements

__all__ = ["AppleAdapter", "check_apple_requirements"]
