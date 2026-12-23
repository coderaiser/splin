from splin import template
from splin.plugins._library import qualified, renamed

SOLVE = '__a(__b, __c).solution'
NEW = 'torch.linalg.solve'


def report():
    return "Use 'torch.linalg.solve()' instead of 'torch.solve()'"


def match():
    return {SOLVE: isTorchSolve}


def replace():
    return {SOLVE: toLinalg}


def isTorchSolve(variables, path):
    func = variables['__a']
    return qualified(path, func) == 'torch.solve' and bool(renamed(path, func, NEW))


def toLinalg(variables, path):
    func = renamed(path, variables['__a'], NEW)
    return template(
        f'{func}(__c, __b)', {'__b': variables['__b'].value, '__c': variables['__c'].value}
    )
