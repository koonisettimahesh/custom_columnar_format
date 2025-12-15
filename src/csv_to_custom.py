from writer import write_ccf
from format import *

schema = {
    "id": TYPE_INT32,
    "price": TYPE_FLOAT64,
    "name": TYPE_STRING
}

write_ccf("src/sample.csv", "output.ccf", schema)
print("CSV converted to custom format")
