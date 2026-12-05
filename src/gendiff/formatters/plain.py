def format_value(value):
    if isinstance(value, (dict, list)):
        return '[complex value]'
    if isinstance(value, bool):
        return 'true' if value else 'false'
    if value is None:
        return 'null'
    if isinstance(value, str):
        return f"'{value}'"
    return str(value)


def format_plain(diff, path=''):
    lines = []

    for node in diff:
        key = node['key']
        node_type = node['type']
        current_path = f'{path}.{key}' if path else key

        if node_type == 'nested':
            nested_lines = format_plain(node['children'], current_path)
            if nested_lines:
                lines.append(nested_lines)
        elif node_type == 'added':
            val = format_value(node['value'])
            lines.append(
                f"Property '{current_path}' was added with value: {val}"
            )
        elif node_type == 'removed':
            lines.append(f"Property '{current_path}' was removed")
        elif node_type == 'updated':
            old_val = format_value(node['old_value'])
            new_val = format_value(node['new_value'])
            lines.append(
                f"Property '{current_path}' was updated. "
                f'From {old_val} to {new_val}'
            )

    return '\n'.join(lines)
