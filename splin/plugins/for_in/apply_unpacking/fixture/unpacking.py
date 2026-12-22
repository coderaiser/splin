flat = [x for row in rows for x in row]
unique = {x for row in rows for x in row}
lazy = (x for row in rows for x in row)
total = sum(x for row in rows for x in row)
merged = {k: v for d in ds for k, v in d.items()}
filtered = [x for row in rows if row for x in row]
deep = [y for a in b for c in a for y in c]
