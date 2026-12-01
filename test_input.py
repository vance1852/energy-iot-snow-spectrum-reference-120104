import json
from pathlib import Path
import shutil
import tempfile
import unittest

from read_input import read_input


class InputTest(unittest.TestCase):
    def test_keeps_raw_content(self):
        """原始规程与设备资料原样保留。"""
        source, records = read_input()
        self.assertEqual(source, Path("fixtures/program.txt").read_bytes())
        self.assertEqual(records, json.loads(Path("fixtures/records.json").read_bytes()))

    def test_reads_relocated_directory(self):
        """目录迁移不改变资料读取结果。"""
        with tempfile.TemporaryDirectory() as root:
            copied = Path(root) / "copy"
            shutil.copytree("fixtures", copied)
            self.assertEqual(read_input(copied), read_input())

    def test_reports_integrity_mismatch(self):
        """清单未更新时能识别两类资料变动。"""
        with tempfile.TemporaryDirectory() as root:
            for name in ("program.txt", "records.json"):
                copied = Path(root) / name
                shutil.copytree("fixtures", copied)
                with (copied / name).open("ab") as target:
                    target.write(b"\n")
                with self.assertRaisesRegex(ValueError, name):
                    read_input(copied)
