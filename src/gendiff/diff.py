from pathlib import Path

from gendiff.parser import parse


def get_file_data(file_path):
    path = Path(file_path)
    content = path.read_text(encoding='utf-8')
    data_format = path.suffix.lstrip('.').lower()
    return parse(content, data_format)


def format_value(value):
    if isinstance(value, bool):
        return 'true' if value else 'false'
    if value is None:
        return 'null'
    return str(value)


def generate_diff(file_path1, file_path2, format_name='stylish'):
    data1 = get_file_data(file_path1)
    data2 = get_file_data(file_path2)

    keys = sorted(data1.keys() | data2.keys())
    lines = ['{']

    for key in keys:
        if key not in data2:
            lines.append(f'  - {key}: {format_value(data1[key])}')
        elif key not in data1:
            lines.append(f'  + {key}: {format_value(data2[key])}')
        elif data1[key] == data2[key]:
            lines.append(f'    {key}: {format_value(data1[key])}')
        else:
            lines.append(f'  - {key}: {format_value(data1[key])}')
            lines.append(f'  + {key}: {format_value(data2[key])}')

    lines.append('}')
    return '\n'.join(lines)
