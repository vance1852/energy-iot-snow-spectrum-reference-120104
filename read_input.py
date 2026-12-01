import argparse
from hashlib import sha256
import json
from pathlib import Path


def read_input(folder="fixtures"):
    """读取并核对工位规程和原始记录。"""
    directory = Path(folder)
    manifest = json.loads((directory / "manifest.json").read_bytes())
    contents = {}
    for name in ("program.txt", "records.json"):
        data = (directory / name).read_bytes()
        if sha256(data).hexdigest() != manifest[name]:
            raise ValueError(f"原始资料与清单不符 {name}")
        contents[name] = data
    return contents["program.txt"], json.loads(contents["records.json"])


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="查看设备资料摘要")
    parser.add_argument("folder", nargs="?", default="fixtures")
    args = parser.parse_args()
    source, records = read_input(args.folder)
    print(json.dumps({"bytes":len(source), "fields":sorted(records)}))
