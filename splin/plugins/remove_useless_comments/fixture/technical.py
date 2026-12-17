#!/usr/bin/env python
# -*- coding: utf-8 -*-
import os  # noqa: F401
import sys  # type: ignore[import]
import re  # pylint: disable=unused-import
import json  # NOQA


def f():  # pragma: no cover
    return 1  # ty: ignore[invalid-return-type]


def g(a, b):  # noqa: PLR0913 - One keyword per option.
    return (
        a,  # pyright: ignore[reportGeneralTypeIssues]
        b,
    )


# fmt: off
matrix = [1, 0, 0,
          0, 1, 0]
# fmt: on

x = 1  # nosec B101
y = 2  # fmt: skip
z = 3  # ruff: noqa
