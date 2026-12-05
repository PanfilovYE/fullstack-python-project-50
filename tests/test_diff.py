import json
from pathlib import Path

from gendiff import generate_diff

TEST_DATA_DIR = Path(__file__).parent / 'test_data'


def get_test_data_path(filename):
    return str(TEST_DATA_DIR / filename)


def read_file(filename):
    return (TEST_DATA_DIR / filename).read_text(encoding='utf-8').rstrip('\n')


def test_flat_json():
    file1 = get_test_data_path('file1.json')
    file2 = get_test_data_path('file2.json')
    expected = read_file('expected_flat.txt')
    assert generate_diff(file1, file2) == expected


def test_flat_yaml():
    file1 = get_test_data_path('file1.yml')
    file2 = get_test_data_path('file2.yaml')
    expected = read_file('expected_flat.txt')
    assert generate_diff(file1, file2) == expected


def test_nested_json_stylish():
    file1 = get_test_data_path('nested_file1.json')
    file2 = get_test_data_path('nested_file2.json')
    expected = read_file('expected_stylish.txt')
    assert generate_diff(file1, file2) == expected


def test_nested_yaml_stylish():
    file1 = get_test_data_path('nested_file1.yml')
    file2 = get_test_data_path('nested_file2.yaml')
    expected = read_file('expected_stylish.txt')
    assert generate_diff(file1, file2, 'stylish') == expected


def test_nested_json_plain():
    file1 = get_test_data_path('nested_file1.json')
    file2 = get_test_data_path('nested_file2.json')
    expected = read_file('expected_plain.txt')
    assert generate_diff(file1, file2, 'plain') == expected


def test_nested_yaml_plain():
    file1 = get_test_data_path('nested_file1.yml')
    file2 = get_test_data_path('nested_file2.yaml')
    expected = read_file('expected_plain.txt')
    assert generate_diff(file1, file2, 'plain') == expected


def test_nested_json_format():
    file1 = get_test_data_path('nested_file1.json')
    file2 = get_test_data_path('nested_file2.json')
    result = generate_diff(file1, file2, 'json')
    parsed = json.loads(result)
    assert isinstance(parsed, list)
    keys = [node['key'] for node in parsed]
    assert keys == ['common', 'group1', 'group2', 'group3']


def test_nested_yaml_json_format():
    file1 = get_test_data_path('nested_file1.yml')
    file2 = get_test_data_path('nested_file2.yaml')
    json_file1 = get_test_data_path('nested_file1.json')
    json_file2 = get_test_data_path('nested_file2.json')
    assert generate_diff(file1, file2, 'json') == generate_diff(
        json_file1, json_file2, 'json'
    )
