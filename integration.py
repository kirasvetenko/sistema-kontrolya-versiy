import subprocess
import sys
import json
from pathlib import Path

target = sys.argv[1]
def run(arg, data=b""):
    return subprocess.run([sys.executable, target, arg], input=data, capture_output=True)

sample = "Кира Свитенко\nGit".encode()
assert json.loads(run("-", sample).stdout) == {"lines": 2, "words": 3}
assert json.loads(run("features.txt").stdout)["lines"] == 3
assert run("-", b"\xff").returncode == 2
assert run("missing-file-example.txt").returncode == 2
print("4 integration tests passed")
assert json.loads(run("-", b"\xef\xbb\xbf").stdout)["words"] == 0
print("BOM regression passed")
