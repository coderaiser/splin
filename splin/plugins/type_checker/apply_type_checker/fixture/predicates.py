def is_literal(node):
    return isInteger(node) or isFloat(node) or isSimpleString(node.value)
