# Custom Columnar File Format (CCF) Project Summary

## What This Project Does
This project is about building a simple file format, like a mini‑Parquet or ORC, for storing data in a better way for analysis. We call it **CCF (Custom Columnar File Format)**.

The main idea is to change how data is saved: instead of storing all the values for one row together, we store all the values for one **column** together. This makes analytical work much faster.

By finishing this, you show you understand important technical ideas like reading and writing binary data, shrinking file size with compression, and managing metadata.

---

## Project Goals
1. **Define the File Rules:** Create a document (`SPEC.md`) that describes the exact byte‑by‑byte rules for saving the data in the new binary format.  
2. **Write the Data:** Build a tool (`writer.py`) that takes normal CSV data and turns it into the compressed, columnar CCF file.  
3. **Read the Data:** Build a tool (`reader.py`) that can read the CCF file. Crucially, it must be able to read **only the columns you ask for** without touching the others (this is called "selective read").  
4. **Create Simple Tools:** Make command‑line tools for easy conversion:  
   * `csv_to_custom`: Go from CSV to CCF.  
   * `custom_to_csv`: Go from CCF back to CSV.  
5. **Prove It Works:** Run automated tests to check if the data is saved and recovered correctly, and to check if the selective read is actually faster.  

---

## Project Files (Where Everything Is)
```
custom_columnar_format/
├── SPEC.md         # The document with all the binary layout rules.
├── README.md       # (You are reading this now!) The project guide.
├── src/            # Contains all the Python code:
│   ├── writer.py
│   ├── reader.py
│   ├── csv_to_custom.py  # The tool to write the file.
│   └── custom_to_csv.py  # The tool to read the file.
└── tests/          # Contains the files to run checks:
    ├── test_roundtrip.py
    └── test_performance.py
```

---

## How to Get Started

### Requirements
You just need **Python 3.8 or newer**. No extra libraries are needed, only Python's built‑in tools.

### Installation
```bash
git clone https://github.com/koonisettimahesh/custom_columnar_format.git
cd custom_columnar_format
```

---

## How to Use the Tools
The sample data is in `src/sample.csv`.

### 1. Convert CSV to CCF
This command reads the CSV and creates the binary CCF file (`src/output.ccf`):

```bash
python src/csv_to_custom.py src/sample.csv src/output.ccf
```

**Output you should see:**
```
CSV converted to custom format
```

### 2. Convert CCF back to CSV
This command reads the binary CCF file and creates a CSV file (`src/restored.csv`):

```bash
python src/custom_to_csv.py src/output.ccf src/restored.csv
```

**Output you should see:**
```
Custom format converted back to CSV
```

To confirm success, the `src/sample.csv` file should be **exactly the same** as the `src/restored.csv` file:
```bash
diff src/sample.csv src/restored.csv
```

---

## How to Run Tests

### A. Data Correctness Test (Round‑trip)
```bash
python tests/test_roundtrip.py
```
**Expected output:**
```
Round-trip test passed
```

### B. Performance Test (Selective Read)
```bash
python tests/test_performance.py
```
**Example output:**
```
Performance Test Result
------------------------
Rows: 50000
CCF selective read time: 0.12 seconds  (Fast!)
CSV full scan time     : 0.45 seconds  (Slower!)
Result: CCF is faster (as expected)
```

---

## The File Rules
All the exact rules for how the file is put together are in [SPEC.md](SPEC.md).  
The key point is how the **header** stores the **byte position (offset)** of every column. This offset is what allows the reader to jump straight to the data it needs.

### Visual Layout
```
+---------+----------------+----------------+------+
| Header  | Column Block 1 | Column Block 2 | ...  |
+---------+----------------+----------------+------+
```
