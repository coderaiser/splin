from enum import IntEnum
from other import Enum


class A(str, Enum):
    pass


class B(int, IntEnum):
    pass


class C(str):
    pass


from enum import *
import enum
