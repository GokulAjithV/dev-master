
# Example Query:
# SELECT name FROM users WHERE age > 30 LIMIT 2;
# Limit (2)                  ← top: stops after 2 rows
#   └─ Seq Scan on users     ← bottom: reads rows
#        Filter: age > 30    ← drops rows that don't match

users = [("Asha", 31), ("Ravi", 19), ("Meena", 42), ("Kiran", 25), ("Divya", 37)]

def scan(rows):
    for r in rows:
        print("read: ", r)
        if r[1] > 30:
            yield r

def limit(child, n):
    for _ in range(n):
        row = next(child, None)
        if not row:
            return 
        yield row

def sort(child):
    yield from sorted(child, key=lambda r: r[1])

print(list(limit(scan(users), 2)))
print(list(limit(sort(scan(users)), 2)))