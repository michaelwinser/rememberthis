import re
from pathlib import Path

from rememberthis.store import append_entry, read_entries, read_log


class TestAppendEntry:
    def test_creates_file_and_dirs(self, tmp_path: Path) -> None:
        log_path = tmp_path / "sub" / "dir" / "items.log"
        append_entry(log_path, "drill is in the garage")
        assert log_path.exists()

    def test_entry_format(self, tmp_log: Path) -> None:
        append_entry(tmp_log, "drill is in the garage")
        content = tmp_log.read_text()
        # Should be YYYY-MM-DD HH:MM + space + text + newline
        assert re.match(r"\d{4}-\d{2}-\d{2} \d{2}:\d{2} drill is in the garage\n$", content)

    def test_appends_multiple_entries(self, tmp_log: Path) -> None:
        append_entry(tmp_log, "drill in garage")
        append_entry(tmp_log, "passport in drawer")
        lines = tmp_log.read_text().strip().splitlines()
        assert len(lines) == 2
        assert "drill in garage" in lines[0]
        assert "passport in drawer" in lines[1]

    def test_returns_formatted_line(self, tmp_log: Path) -> None:
        line = append_entry(tmp_log, "drill in garage")
        assert "drill in garage" in line
        assert re.match(r"\d{4}-\d{2}-\d{2} \d{2}:\d{2} ", line)


class TestReadLog:
    def test_empty_when_no_file(self, tmp_path: Path) -> None:
        assert read_log(tmp_path / "nonexistent.log") == ""

    def test_returns_full_contents(self, tmp_log: Path) -> None:
        append_entry(tmp_log, "item one")
        append_entry(tmp_log, "item two")
        content = read_log(tmp_log)
        assert "item one" in content
        assert "item two" in content


class TestReadEntries:
    def test_empty_list_when_no_file(self, tmp_path: Path) -> None:
        assert read_entries(tmp_path / "nonexistent.log") == []

    def test_returns_non_empty_lines(self, tmp_log: Path) -> None:
        append_entry(tmp_log, "item one")
        append_entry(tmp_log, "item two")
        entries = read_entries(tmp_log)
        assert len(entries) == 2

    def test_skips_blank_lines(self, tmp_log: Path) -> None:
        tmp_log.write_text("line one\n\n\nline two\n")
        entries = read_entries(tmp_log)
        assert len(entries) == 2
