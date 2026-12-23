createTypeChecker(['Name', isA])
createTypeChecker(['+: -> Name', '-: -> Call'])
createTypeChecker([('+', isA), ('+: -> Name',)])
