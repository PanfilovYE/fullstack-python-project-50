from pathlib import Path

from gendiff import generate_diff

TEST_DATA_DIR = Path(__file__).parent / 'test_data'


def get_test_data_path(filename):
    return str(TEST_DATA_DIR / filename)


def read_file(filename):
    return (TEST_DATA_DIR / filename).read_text(encoding='utf-8').strip()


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
