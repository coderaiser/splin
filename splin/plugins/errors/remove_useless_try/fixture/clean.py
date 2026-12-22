try:
    a()
except E:
    pass
try:
    a()
except E:
    raise F
try:
    a()
except E as e:
    raise e
try:
    a()
except E:
    raise
finally:
    b()
try:
    a()
except E:
    raise
else:
    b()
try:
    a()
finally:
    b()
try: a()
except E:
    raise


try:
    a()
except E: raise
try:
    a()
except E:
    if a:
        raise
