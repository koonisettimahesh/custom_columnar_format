# Custom Columnar File Format (CCF)

## Overview
CCF is a simple columnar binary file format inspired by Parquet and ORC.
Each column is stored contiguously and compressed, enabling efficient
selective column reads.

Byte order: Little-endian  
Compression: zlib  
String encoding: UTF-8

---

## File Layout

| Header | Column Block 1 | Column Block 2 | ... |

---

## Header Layout

### Fixed Header
| Field | Size |
|------|------|
| Magic Number | 4 bytes ("CCF1") |
| Version | 1 byte |
| Number of Columns | 4 bytes (int32) |
| Number of Rows | 8 bytes (int64) |
| Schema Length | 4 bytes (int32) |

---

### Schema Section (Repeated for each column)

| Field | Size |
|------|------|
| Column Name Length | 2 bytes |
| Column Name | N bytes |
| Data Type | 1 byte |
| Data Offset | 8 bytes |
| Compressed Size | 8 bytes |
| Uncompressed Size | 8 bytes |

#### Data Type Codes
- 1 → INT32
- 2 → FLOAT64
- 3 → STRING

---

## Column Data Blocks

### INT32
Sequence of int32 values.

### FLOAT64
Sequence of float64 values.

### STRING
| num_strings (4B) |
| offsets array (num_strings + 1) * 4B |
| concatenated UTF-8 bytes |

Offsets indicate string boundaries.
