for item in items:
    if skip(item):
        continue
    run(item)

for item in items:
    run(item)
    if done(item):
        continue

while ready():
    run()
