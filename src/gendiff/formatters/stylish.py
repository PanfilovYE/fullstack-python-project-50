INDENT_SIZE = 4
LEFT_SHIFT = 2


def make_indent(depth, with_sign=True):
    spaces = depth * INDENT_SIZE - (LEFT_SHIFT if with_sign else 0)
    return ' ' * spaces


def stringify(value, depth):
    if isinstance(value, dict):
        lines = ['{']
        inner_indent = make_indent(depth + 1, with_sign=False)
        closing_indent = make_indent(depth, with_sign=False)
        for k, v in value.items():
            formatted = stringify(v, depth + 1)
            lines.append(f'{inner_indent}{k}: {formatted}')
        lines.append(f'{closing_indent}}}')
        return '\n'.join(lines)
    if isinstance(value, bool):
        return 'true' if value else 'false'
    if value is None:
        return 'null'
    return str(value)


def format_stylish(diff, depth=1):
    lines = ['{']
    indent = make_indent(depth, with_sign=True)
    closing_indent = make_indent(depth - 1, with_sign=False)

    for node in diff:
        key = node['key']
        node_type = node['type']

        if node_type == 'nested':
            nested_str = format_stylish(node['children'], depth + 1)
            lines.append(f'{indent}  {key}: {nested_str}')
        elif node_type == 'added':
            val = stringify(node['value'], depth)
            lines.append(f'{indent}+ {key}: {val}')
        elif node_type == 'removed':
            val = stringify(node['value'], depth)
            lines.append(f'{indent}- {key}: {val}')
        elif node_type == 'unchanged':
            val = stringify(node['value'], depth)
            lines.append(f'{indent}  {key}: {val}')
        elif node_type == 'updated':
            old_val = stringify(node['old_value'], depth)
            new_val = stringify(node['new_value'], depth)
            lines.append(f'{indent}- {key}: {old_val}')
            lines.append(f'{indent}+ {key}: {new_val}')

    lines.append(f'{closing_indent}}}')
    return '\n'.join(lines)
