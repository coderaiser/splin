def declare():
    return {
        'is_number': f'def is_number(): pass',
        'load': TEMPLATE,
        'is_string': f'def is_number(): {body}',
    }
