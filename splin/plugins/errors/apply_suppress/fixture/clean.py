try:
    a()
except:
    pass
try:
    a()
except E:
    b()
try:
    a()
except E as e:
    pass
try:
    a()
except E:
    pass
finally:
    b()
try:
    a()
except E:
    pass
except F:
    pass
try: a()
except E:
    pass


try:
    a()
except E: pass


def b(suppress):
    try:
        a()
    except E:
        pass


def suppress():
    try:
        a()
    except E:
        pass


suppress = 2
