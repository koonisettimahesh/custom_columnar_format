import struct
import zlib
from format import *

def read_ccf(path, columns=None):
    with open(path, "rb") as f:
        assert f.read(4) == MAGIC
        version = struct.unpack("<B", f.read(1))[0]
        num_cols = struct.unpack("<i", f.read(4))[0]
        num_rows = struct.unpack("<q", f.read(8))[0]
        schema_len = struct.unpack("<i", f.read(4))[0]

        schema = []
        for _ in range(num_cols):
            name_len = struct.unpack("<H", f.read(2))[0]
            name = f.read(name_len).decode()
            dtype = struct.unpack("<B", f.read(1))[0]
            offset = struct.unpack("<Q", f.read(8))[0]
            comp_size = struct.unpack("<Q", f.read(8))[0]
            raw_size = struct.unpack("<Q", f.read(8))[0]
            schema.append((name, dtype, offset, comp_size))

        result = {}
        for name, dtype, offset, size in schema:
            if columns and name not in columns:
                continue
            f.seek(offset)
            data = zlib.decompress(f.read(size))

            if dtype == TYPE_INT32:
                result[name] = list(struct.unpack(f"<{num_rows}i", data))
            elif dtype == TYPE_FLOAT64:
                result[name] = list(struct.unpack(f"<{num_rows}d", data))
            else:
                n = struct.unpack("<i", data[:4])[0]
                offs = struct.unpack(f"<{n+1}i", data[4:4+(n+1)*4])
                blob = data[4+(n+1)*4:]
                result[name] = [
                    blob[offs[i]:offs[i+1]].decode("utf-8")
                    for i in range(n)
                ]

        return result
