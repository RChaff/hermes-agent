"""Smoke tests for the Apple/iOS platform wiring.

These validate that the fork's integration edits exist — enum entry, factory
branch, authorization maps, toolset, cron platform_map, send_message_tool
platform_map. The adapter itself is tested in the shinra-companion repo
(plugin/hermes_apple_platform/tests/).
"""

from __future__ import annotations

import importlib
import pytest


def test_platform_enum_has_apple() -> None:
    from gateway.config import Platform

    assert Platform.APPLE.value == "apple"


def test_apple_env_override_sets_enabled(monkeypatch: pytest.MonkeyPatch) -> None:
    from gateway.config import GatewayConfig, Platform, _apply_env_overrides

    config = GatewayConfig()
    monkeypatch.setenv("APPLE_ADAPTER_ENABLED", "1")
    _apply_env_overrides(config)
    assert Platform.APPLE in config.platforms
    assert config.platforms[Platform.APPLE].enabled is True


def test_apple_in_authorization_maps() -> None:
    # The maps are defined inline in GatewayRunner._is_user_authorized;
    # smoke-check by string-searching the source.
    import inspect

    from gateway.run import GatewayRunner

    src = inspect.getsource(GatewayRunner._is_user_authorized)
    assert "APPLE_ALLOWED_DEVICES" in src
    assert "APPLE_ALLOW_ALL_DEVICES" in src


def test_apple_in_create_adapter_factory() -> None:
    import inspect

    from gateway.run import GatewayRunner

    src = inspect.getsource(GatewayRunner._create_adapter)
    assert "Platform.APPLE" in src
    assert "gateway.platforms.apple" in src


def test_apple_in_cron_platform_map() -> None:
    import inspect

    from cron import scheduler

    src = inspect.getsource(scheduler)
    assert '"apple": Platform.APPLE' in src


def test_apple_in_send_message_platform_map() -> None:
    import inspect

    from tools import send_message_tool

    src = inspect.getsource(send_message_tool)
    assert '"apple": Platform.APPLE' in src
    assert "_send_apple" in src


def test_hermes_apple_toolset_exists() -> None:
    from toolsets import TOOLSETS

    assert "hermes-apple" in TOOLSETS
    # And it's reachable through the gateway composite.
    gateway = TOOLSETS["hermes-gateway"]
    assert "hermes-apple" in gateway.get("includes", [])


def test_platform_hint_exists() -> None:
    from agent.prompt_builder import PLATFORM_HINTS

    assert "apple" in PLATFORM_HINTS
    assert PLATFORM_HINTS["apple"]  # non-empty


def test_adapter_importable_if_installed() -> None:
    """When hermes_apple_platform is pip-installed, the shim should import."""
    try:
        module = importlib.import_module("gateway.platforms.apple")
    except ImportError:
        pytest.skip("hermes_apple_platform not installed in this environment")
    assert hasattr(module, "AppleAdapter")
    assert hasattr(module, "check_apple_requirements")
