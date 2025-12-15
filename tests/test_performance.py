import os
import sys
import csv
import time

# allow access to src files
sys.path.append("src")

from writer import write_ccf
from reader import read_ccf
from format import *

CSV_FILE = "tests/perf_data.csv"
CCF_FILE = "tests/perf_data.ccf"
ROWS = 50000   # enough to see difference

schema = {
    "id": TYPE_INT32,
    "value": TYPE_FLOAT64,
    "name": TYPE_STRING,
    "target": TYPE_INT32
}

# ---------- Step 1: Create large CSV ----------
if not os.path.exists(CSV_FILE):
    with open(CSV_FILE, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(schema.keys())
        for i in range(ROWS):
            writer.writerow([i, i * 0.1, f"name_{i}", i % 100])

# ---------- Step 2: Write CCF ----------
write_ccf(CSV_FILE, CCF_FILE, schema)

# ---------- Step 3: Measure CCF selective read ----------
start = time.time()
data = read_ccf(CCF_FILE, columns=["target"])
ccf_time = time.time() - start

# ---------- Step 4: Measure CSV full scan ----------
start = time.time()
values = []
with open(CSV_FILE) as f:
    reader = csv.DictReader(f)
    for row in reader:
        values.append(int(row["target"]))
csv_time = time.time() - start

# ---------- Step 5: Results ----------
print("\nPerformance Test Result")
print("------------------------")
print("Rows:", ROWS)
print("CCF selective read time:", round(ccf_time, 4), "seconds")
print("CSV full scan time     :", round(csv_time, 4), "seconds")

if ccf_time < csv_time:
    print("Result: CCF is faster (as expected)")
else:
    print("Result: CSV was faster (small data effect)")

# ---------- Cleanup ----------
os.remove(CSV_FILE)
os.remove(CCF_FILE)
