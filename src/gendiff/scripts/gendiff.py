import argparse

from gendiff import generate_diff


def main():
    parser = argparse.ArgumentParser(
        prog='gendiff',
        description='Compares two configuration files and shows a difference.',
    )
    parser.add_argument('first_file')
    parser.add_argument('second_file')
    parser.add_argument(
        '-f',
        '--format',
        default='stylish',
        help='set format of output',
    )
    args = parser.parse_args()

    try:
        diff = generate_diff(args.first_file, args.second_file, args.format)
    except FileNotFoundError as error:
        print(f'Error: {error.strerror}: {error.filename}')
        raise SystemExit(1) from error

    print(diff)

if __name__ == '__main__':
    main()
