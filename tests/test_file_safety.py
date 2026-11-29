import json

import pytest


def test_atomic_save_preserves_previous_snapshot(tmp_path):
    from beaverhabits.storage.user_file import write_json_snapshot

    path = tmp_path / "habits.json"
    write_json_snapshot(path, json.dumps({"name": "阅读", "done": False}))
    write_json_snapshot(path, json.dumps({"name": "阅读", "done": True}))
    assert json.loads(path.read_text(encoding="utf-8"))["done"] is True
    assert (
        json.loads(path.with_suffix(".json.bak").read_text(encoding="utf-8"))["done"]
        is False
    )


def test_interrupted_replace_keeps_original_file(tmp_path, monkeypatch):
    import os
    from beaverhabits.storage.user_file import write_json_snapshot

    path = tmp_path / "habits.json"
    path.write_text('{"name": "reading"}', encoding="utf-8")
    replace = os.replace

    def interrupt(source, destination):
        if str(destination) == str(path):
            raise OSError("simulated interruption")
        replace(source, destination)

    monkeypatch.setattr(os, "replace", interrupt)
    with pytest.raises(OSError, match="simulated"):
        write_json_snapshot(path, '{"name": "new"}')
    assert json.loads(path.read_text(encoding="utf-8")) == {"name": "reading"}


def test_recover_from_last_good_backup(tmp_path):
    from beaverhabits.storage.user_file import FilePersistentDict

    path = tmp_path / "habits.json"
    path.write_text('{"broken":', encoding="utf-8")
    path.with_suffix(".json.bak").write_text(
        '{"data": {"habits": []}}', encoding="utf-8"
    )
    loaded = FilePersistentDict(path, encoding="utf-8")
    assert loaded["data"]["habits"] == []


async def test_flush_saves_latest_state_before_shutdown(tmp_path):
    from beaverhabits.storage.user_file import FilePersistentDict

    path = tmp_path / "habits.json"
    storage = FilePersistentDict(path, encoding="utf-8")
    storage["data"] = {"habits": [{"name": "每天阅读"}]}
    await storage.flush()
    assert (
        json.loads(path.read_text(encoding="utf-8"))["data"]["habits"][0]["name"]
        == "每天阅读"
    )
