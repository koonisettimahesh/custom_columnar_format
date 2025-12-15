import csv
from reader import read_ccf

data = read_ccf("output.ccf")

with open("restored.csv", "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(data.keys())
    for i in range(len(next(iter(data.values())))):
        writer.writerow([data[c][i] for c in data])

print("Custom format converted back to CSV")
