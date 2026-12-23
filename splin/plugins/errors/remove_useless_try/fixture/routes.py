try:
    a()
except A:
    raise
    b()

try:
    a()
except A:
    b(); raise
