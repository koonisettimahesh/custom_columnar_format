import os
import sys

# Add src directory to Python path
sys.path.append(os.path.abspath("src"))

from writer import write_ccf
from reader import read_ccf
from format import *

schema = {
    "id": TYPE_INT32,
    "price": TYPE_FLOAT64,
    "name": TYPE_STRING
}

write_ccf("src/sample.csv", "test.ccf", schema)
data = read_ccf("test.ccf")

assert data["id"] == [1, 2, 3]
assert data["price"] == [10.5, 20.0, 15.75]
assert data["name"] == ["apple", "banana", "orange"]

os.remove("test.ccf")
print("Round-trip test passed")
