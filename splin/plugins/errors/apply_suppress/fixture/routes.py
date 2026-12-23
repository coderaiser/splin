try:
    a()
except A: pass

try:
    a()
except A:
    pass
    pass

try:
    a()
except A:
    for x in y:
        pass

try:
    a()
except A:
    pass; pass
