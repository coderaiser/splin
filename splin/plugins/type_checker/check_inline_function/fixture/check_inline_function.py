createTypeChecker(
    [
        ('-: name', '!=', lambda _, options: options['name']),
        ('-: path', lambda path, options: options['path'] != path),
        ('+', lambda _: True),
    ]
)
