from pathlib import Path
from src.data_utils import read_csv, write_csv, read_json, write_json, flatten_dict, chunk_list


class TestCSV:
    def test_roundtrip(self, tmp_path: Path):
        data = [{"name": "Alice", "role": "engineer"}, {"name": "Bob", "role": "designer"}]
        p = tmp_path / "test.csv"
        write_csv(p, data)
        result = read_csv(p)
        assert len(result) == 2
        assert result[0]["name"] == "Alice"


class TestJSON:
    def test_roundtrip(self, tmp_path: Path):
        data = {"key": "value", "num": 42}
        p = tmp_path / "test.json"
        write_json(p, data)
        result = read_json(p)
        assert result["key"] == "value"
        assert result["num"] == 42


class TestFlattenDict:
    def test_flattens_nested(self):
        d = {"a": {"b": 1, "c": 2}, "d": 3}
        flat = flatten_dict(d)
        assert flat["a.b"] == 1
        assert flat["a.c"] == 2
        assert flat["d"] == 3


class TestChunkList:
    def test_chunks_evenly(self):
        result = chunk_list([1, 2, 3, 4, 5], 2)
        assert result == [[1, 2], [3, 4], [5]]
