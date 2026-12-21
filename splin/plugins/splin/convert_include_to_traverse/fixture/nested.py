def rule():
    def include():
        return {'ClassDef': visit}

    return include
