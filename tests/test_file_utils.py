from pathlib import Path
from src.file_utils import ensure_dir, safe_delete, file_hash, walk_files, split_path


class TestEnsureDir:
    def test_creates_directory(self, tmp_path: Path):
        d = tmp_path / "new" / "dir"
        result = ensure_dir(d)
        assert result.exists()
        assert result.is_dir()


class TestSafeDelete:
    def test_deletes_file(self, tmp_path: Path):
        f = tmp_path / "test.txt"
        f.write_text("hello")
        assert safe_delete(f) is True
        assert not f.exists()

    def test_nonexistent_returns_false(self):
        assert safe_delete("/nonexistent/path") is False


class TestFileHash:
    def test_consistent_hash(self, tmp_path: Path):
        f = tmp_path / "data.txt"
        f.write_text("test content")
        h1 = file_hash(f)
        h2 = file_hash(f)
        assert h1 == h2
        assert len(h1) == 64  # sha256 hex


class TestWalkFiles:
    def test_finds_files(self, tmp_path: Path):
        (tmp_path / "a.txt").write_text("a")
        (tmp_path / "sub").mkdir()
        (tmp_path / "sub" / "b.txt").write_text("b")
        files = list(walk_files(tmp_path, "*"))
        assert len(files) == 2


class TestSplitPath:
    def test_splits_absolute(self):
        parts = split_path("/a/b/c")
        assert "c" in parts
