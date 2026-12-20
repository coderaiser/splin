def replace():
    return {
        **convert('run(__args)'),
        **convert('cutEnv(__args)'),
    }
