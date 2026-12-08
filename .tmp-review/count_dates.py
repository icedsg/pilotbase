import calendar
import collections
import csv

rows = list(csv.DictReader(open(".tmp-review/parking.csv", encoding="utf-8")))
counts = collections.Counter(row.get("vehicle_expiration_date", "") for row in rows)
print(len(rows), counts["0"], counts["88888888"], counts["20260930"])
values = [value for value in counts if value and value not in {"0", "88888888"}]
strict, bad, day_zero = [], [], []
for value in values:
    try:
        if len(value) != 8 or not value.isdigit():
            bad.append(value)
            continue
        year, month, day = map(int, (value[:4], value[4:6], value[6:]))
        if day == 0:
            day_zero.append(value)
            continue
        if not 1 <= month <= 12 or not 1 <= day <= calendar.monthrange(year, month)[1]:
            bad.append(value)
            continue
        strict.append(value)
    except Exception:
        bad.append(value)
print("strict rows", sum(counts[value] for value in strict))
print("bad rows", sum(counts[value] for value in bad))
print("day0 rows", sum(counts[value] for value in day_zero))
print("bad", [(value, counts[value]) for value in bad])
