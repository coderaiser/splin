import re

x = re.findall('[ab]+', s)
y = re.compile('[a-zz]')
y = re.compile(f'[aa]{x}')
z = re.compile('\\d[aa]')
