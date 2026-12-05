from pathlib import Path

from gendiff.diff_builder import build_diff
from gendiff.formatters import format_diff
from gendiff.parser import parse


def get_file_data(file_path):
    path = Path(file_path)
    content = path.read_text(encoding='utf-8')
    data_format = path.suffix.lstrip('.').lower()
    return parse(content, data_format)


def generate_diff(file_path1, file_path2, format_name='stylish'):
    data1 = get_file_data(file_path1)
    data2 = get_file_data(file_path2)
    diff = build_diff(data1, data2)
    return format_diff(diff, format_name)
