import re

x = re.search('abc', s)
y = re.sub('a+', 'b', s)
z = re.sub('a', r'\1', s)
w = re.sub('a', 'b', s, count=1)
v = re.sub('a', f, s)
if re.search(pattern, s):
    pass
if re.search(b'a', s):
    pass
