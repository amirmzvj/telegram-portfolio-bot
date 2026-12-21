from bot import content
from bot.config import load_settings
import pytest

def test_about_has_name_and_city():
    t = content.about_text(); assert "زینالی" in t and "تبریز" in t

def test_skills_cover_core_stack():
    t = content.skills_text()
    for s in ["Python", "Django", "OpenCV", "Power BI"]: assert s in t

def test_projects_have_https_links():
    assert len(content.PROJECTS) >= 8
    assert all(u.startswith("https://") for _, u in content.PROJECTS)

def test_no_wordpress_or_kaggle():
    blob = content.about_text() + content.skills_text() + content.projects_text()
    assert "WordPress" not in blob and "Kaggle" not in blob

def test_missing_token_raises(monkeypatch):
    monkeypatch.delenv("TELEGRAM_BOT_TOKEN", raising=False)
    with pytest.raises(RuntimeError): load_settings()

def test_settings_from_env(monkeypatch):
    monkeypatch.setenv("TELEGRAM_BOT_TOKEN", "123:abc")
    monkeypatch.setenv("ADMIN_TELEGRAM_ID", "42")
    s = load_settings(); assert s.token == "123:abc" and s.admin_id == 42
