import json

import yaml


def parse(content, data_format):
    if data_format == 'json':
        return json.loads(content)
    if data_format in ('yml', 'yaml'):
        return yaml.safe_load(content)
    raise ValueError(f'Unsupported format: {data_format}')
