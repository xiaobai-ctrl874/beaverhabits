from beaverhabits.configs import Settings, StorageType


def test_offline_profile_overrides_network_integrations():
    config = Settings(
        OFFLINE_MODE=True,
        ENABLE_PLAN=True,
        GOOGLE_ONE_TAP_ENABLED=True,
        SENTRY_DSN="https://example.com/sentry",
        UMAMI_ANALYTICS_ID="analytics-id",
        ENABLE_DAILY_BACKUP=True,
        DATABASE_URL="postgresql+asyncpg://example.com/habits",
        TRUSTED_EMAIL_HEADER="X-Email",
    )
    assert not config.ENABLE_PLAN
    assert not config.GOOGLE_ONE_TAP_ENABLED
    assert not config.SENTRY_DSN
    assert not config.UMAMI_ANALYTICS_ID
    assert not config.ENABLE_DAILY_BACKUP
    assert not config.TRUSTED_EMAIL_HEADER
    assert config.HABITS_STORAGE == StorageType.USER_DISK
    assert config.DATABASE_URL == "sqlite+aiosqlite:///./.user/habits.db"
    assert config.TRUSTED_LOCAL_EMAIL == "local@beaverhabits.com"


def test_online_profile_keeps_existing_settings():
    config = Settings(OFFLINE_MODE=False, ENABLE_PLAN=True, LANGUAGE="en")
    assert config.ENABLE_PLAN
    assert config.LANGUAGE == "en"


def test_local_paths_do_not_depend_on_callers_working_directory(tmp_path, monkeypatch):
    from beaverhabits.local import configure_local_environment

    import os

    monkeypatch.setattr(os, "environ", dict(os.environ))
    monkeypatch.chdir(tmp_path)
    monkeypatch.delenv("NICEGUI_STORAGE_PATH", raising=False)
    root = configure_local_environment()

    assert os.getcwd() == str(root)
    assert os.environ["OFFLINE_MODE"] == "true"
    assert os.environ["NICEGUI_STORAGE_PATH"] == str(root / ".user" / ".nicegui")
    assert os.environ["TEMP"] == str(root / ".runtime" / "tmp")


def test_offline_content_policy_denies_external_origins():
    from beaverhabits.local import OFFLINE_CONTENT_SECURITY_POLICY

    assert "connect-src 'self'" in OFFLINE_CONTENT_SECURITY_POLICY
    assert "font-src 'self' data:" in OFFLINE_CONTENT_SECURITY_POLICY
    assert "https:" not in OFFLINE_CONTENT_SECURITY_POLICY


def test_offline_remote_backup_never_calls_requests(monkeypatch):
    from beaverhabits.configs import settings
    from beaverhabits.core.backup import send_json_file
    from io import BytesIO

    monkeypatch.setattr(settings, "OFFLINE_MODE", True)
    monkeypatch.setattr(
        "requests.post",
        lambda *a, **k: (_ for _ in ()).throw(AssertionError("network called")),
    )
    import pytest

    with pytest.raises(RuntimeError, match="offline"):
        send_json_file(BytesIO(b"{}"), "test", "test")


async def test_offline_user_starts_with_an_empty_list(monkeypatch):
    from unittest.mock import AsyncMock
    from beaverhabits import views
    from beaverhabits.configs import settings

    monkeypatch.setattr(settings, "OFFLINE_MODE", True)
    monkeypatch.setattr(views, "user_create", AsyncMock(return_value=object()))
    save = AsyncMock()
    monkeypatch.setattr(views, "get_or_create_user_habit_list", save)
    await views.register_user("local@beaverhabits.com")
    assert save.call_args.args[1].habits == []
