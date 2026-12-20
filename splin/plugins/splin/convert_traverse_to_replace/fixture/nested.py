def rule():
    def traverse():
        return {
            'f(__a)': 'g(__a)',
        }

    return traverse
