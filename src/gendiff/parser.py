import json
from pathlib import Path


def parse_file(filepath):
    content = Path(filepath).read_text(encoding='utf-8')
    return json.loads(content)
