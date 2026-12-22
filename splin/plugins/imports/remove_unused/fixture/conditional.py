import sys

if sys.version_info >= (3, 11):
    from typing import assert_never
else:

    def assert_never(value):
        pass

if y:
    Parameter = None
else:
    from inspect import Parameter
