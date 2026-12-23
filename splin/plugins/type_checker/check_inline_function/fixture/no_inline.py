createTypeChecker(['+: -> Name', ('+', is_a), ('-: a', '!=', 1)])
run(lambda: 1)
createTypeChecker([('+', run(lambda: 1))])
