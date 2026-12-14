from pathlib import Path

import pytest

from gendiff import generate_diff

TEST_DATA_DIR = Path(__file__).parent / 'test_data'


def get_path(filename):
    return str(TEST_DATA_DIR / filename)


def read_file(filename):
    return (TEST_DATA_DIR / filename).read_text(encoding='utf-8').rstrip('\n')


@pytest.mark.parametrize(
    'file1,file2,format_name,expected_file',
    [
        ('file1.json', 'file2.json', 'stylish', 'expected_flat.txt'),
        ('file1.yml', 'file2.yaml', 'stylish', 'expected_flat.txt'),
        (
            'nested_file1.json',
            'nested_file2.json',
            'stylish',
            'expected_stylish.txt',
        ),
        (
            'nested_file1.yml',
            'nested_file2.yaml',
            'stylish',
            'expected_stylish.txt',
        ),
        (
            'nested_file1.json',
            'nested_file2.json',
            'plain',
            'expected_plain.txt',
        ),
        (
            'nested_file1.yml',
            'nested_file2.yaml',
            'plain',
            'expected_plain.txt',
        ),
        (
            'nested_file1.json',
            'nested_file2.json',
            'json',
            'expected_json.txt',
        ),
        (
            'nested_file1.yml',
            'nested_file2.yaml',
            'json',
            'expected_json.txt',
        ),
    ],
)
def test_generate_diff(file1, file2, format_name, expected_file):
    expected = read_file(expected_file)
    result = generate_diff(get_path(file1), get_path(file2), format_name)
    assert result == expected
