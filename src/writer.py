import csv
import struct
import zlib
from format import *

def write_ccf(csv_path, output_path, schema):
    with open(csv_path, newline="") as f:
        rows = list(csv.DictReader(f))

    num_rows = len(rows)
    columns = {col: [] for col in schema}

    for row in rows:
        for col in schema:
            columns[col].append(row[col])

    column_blocks = []
    for col, dtype in schema.items():
        if dtype == TYPE_INT32:
            raw = b"".join(struct.pack("<i", int(v)) for v in columns[col])
        elif dtype == TYPE_FLOAT64:
            raw = b"".join(struct.pack("<d", float(v)) for v in columns[col])
        else:  # STRING
            offsets = [0]
            data = b""
            for v in columns[col]:
                b = v.encode("utf-8")
                data += b
                offsets.append(len(data))
            raw = struct.pack("<i", num_rows)
            raw += b"".join(struct.pack("<i", o) for o in offsets)
            raw += data

        compressed = zlib.compress(raw)
        column_blocks.append((col, dtype, compressed, len(raw)))

    # Build header
    schema_bytes = b""
    offset = 0
    header_size = 4 + 1 + 4 + 8 + 4

    for col, dtype, comp, raw_size in column_blocks:
        name_bytes = col.encode("utf-8")
        schema_bytes += struct.pack("<H", len(name_bytes))
        schema_bytes += name_bytes
        schema_bytes += struct.pack("<B", dtype)
        schema_bytes += struct.pack("<Q", 0)  # placeholder offset
        schema_bytes += struct.pack("<Q", len(comp))
        schema_bytes += struct.pack("<Q", raw_size)

    offset = header_size + len(schema_bytes)

    final_schema = b""
    idx = 0
    for col, dtype, comp, raw_size in column_blocks:
        name_bytes = col.encode("utf-8")
        final_schema += struct.pack("<H", len(name_bytes))
        final_schema += name_bytes
        final_schema += struct.pack("<B", dtype)
        final_schema += struct.pack("<Q", offset)
        final_schema += struct.pack("<Q", len(comp))
        final_schema += struct.pack("<Q", raw_size)
        offset += len(comp)
        idx += 1

    with open(output_path, "wb") as f:
        f.write(MAGIC)
        f.write(struct.pack("<B", VERSION))
        f.write(struct.pack("<i", len(schema)))
        f.write(struct.pack("<q", num_rows))
        f.write(struct.pack("<i", len(final_schema)))
        f.write(final_schema)
        for _, _, comp, _ in column_blocks:
            f.write(comp)
