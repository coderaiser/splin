from splin import template
from splin.operator import createTypeChecker
from splin.plugins._library import CALL, find_keyword, qualified


def report():
    return "Pass 'indexing' to 'torch.meshgrid()'"


def match():
    return {CALL: isMeshgrid}


def replace():
    return {CALL: addIndexing}


def hasIndexing(_variables, path):
    args = path.node.args
    return bool(find_keyword(args, 'indexing')) or any(arg.star == '**' for arg in args)


def isTorch(variables, path):
    return qualified(path, variables['__a']) == 'torch.meshgrid'


isMeshgrid = createTypeChecker(
    [
        ('-', hasIndexing),
        ('+', isTorch),
    ]
)


def addIndexing(_variables, path):
    path.node.args = [*path.node.args, template("f(indexing='ij')").args[0]]
