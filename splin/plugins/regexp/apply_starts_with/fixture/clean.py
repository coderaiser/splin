import re

x = re.match('abc', s)
if re.match('a.c', s):
    pass
if re.match('abc', s, re.I):
    pass
if re.match('abc', f()):
    pass
if re.match('^', s):
    pass
if re.match('a', s, 0):
    pass
if re.match(*p):
    pass
if re.match('a', string=s):
    pass
