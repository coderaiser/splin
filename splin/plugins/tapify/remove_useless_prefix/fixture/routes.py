import tapify
import os
from os import path
import tapify as other
import tapify, sys


@tapify.test('a: b')
def _(t):
    t.end()
import a.b
