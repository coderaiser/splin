import re

if re.search('abc$', s):
    pass
x = re.search(r'abc\Z', s)
