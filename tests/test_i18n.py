import datetime

import pytest

from beaverhabits.configs import settings


def test_chinese_translation_and_template(monkeypatch):
    from beaverhabits.i18n import t

    monkeypatch.setattr(settings, "LANGUAGE", "zh-CN")
    assert t("Add") == "添加"
    assert t("{days} days ago", days=3) == "3 天前"
    assert t("Unknown user text") == "Unknown user text"


@pytest.mark.parametrize(
    "language,weekday,month", [("zh-CN", "周日", "11月"), ("en", "Sun", "Nov")]
)
def test_calendar_labels(monkeypatch, language, weekday, month):
    from beaverhabits.i18n import weekday_name, month_name

    monkeypatch.setattr(settings, "LANGUAGE", language)
    assert weekday_name(datetime.date(2026, 11, 29).weekday()) == weekday
    assert month_name(11) == month


def test_status_translation_does_not_change_values(monkeypatch):
    from beaverhabits.i18n import completion_label

    monkeypatch.setattr(settings, "LANGUAGE", "zh-CN")
    values = ["yes", "no", "skip", "自定义"]
    assert [completion_label(value) for value in values] == [
        "完成",
        "未完成",
        "跳过",
        "自定义",
    ]
    assert values == ["yes", "no", "skip", "自定义"]


def test_english_fallback(monkeypatch):
    from beaverhabits.i18n import t

    monkeypatch.setattr(settings, "LANGUAGE", "en")
    assert t("Add") == "Add"
