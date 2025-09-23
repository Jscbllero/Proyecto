import tempfile
from pathlib import Path
from src.scripts.storage import append_row, read_csv


def test_append_and_read_csv(tmp_path):
        p = tmp_path / 'testdata'
        p.mkdir()
        file = p / 't.csv'
        row = {'a': '1', 'b': '2'}
        append_row(file, row)
        data = read_csv(file)
        assert len(data) == 1
        assert data[0]['a'] == '1'
