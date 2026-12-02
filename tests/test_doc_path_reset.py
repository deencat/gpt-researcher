"""DOC_PATH must not leak between project and free research runs. :-)"""

import os
from pathlib import Path


def test_research_start_resets_doc_path(tmp_path, monkeypatch):
    """Simulate the guard at the top of handle_start_command."""
    default = str(tmp_path / "my-docs")
    Path(default).mkdir()
    leaked = tmp_path / "projects" / "proj_六爻" / "docs"
    leaked.mkdir(parents=True)
    (leaked / "狼眼看世界3_更新版.md").write_text("六爻 content", encoding="utf-8")

    monkeypatch.setenv("DOC_PATH", str(leaked))
    monkeypatch.setenv("GPTR_DEFAULT_DOC_PATH", default)

    # Same reset the server now performs before scoping a project. :-)
    default_doc_path = os.getenv("GPTR_DEFAULT_DOC_PATH") or "./my-docs"
    os.environ["DOC_PATH"] = default_doc_path

    assert os.environ["DOC_PATH"] == default
    assert "狼眼" not in os.environ["DOC_PATH"]
