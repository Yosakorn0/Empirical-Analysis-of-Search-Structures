# 📊 Empirical Analysis of Search Structures

This project compares the performance of three data structures:

- Binary Search Tree (BST)
- Red-Black Tree (RBT)
- Hash Table (Separate Chaining)

The goal is to evaluate their behavior under different input patterns and dataset sizes.

---

# 🚀 Features

- Supports:
  - Insert(x)
  - Search(x)
- Benchmarks performance on:
  - Random input
  - Sorted input
  - Adversarial input
- Measures:
  - Insertion time
  - Search time
  - Tree height (BST, RBT)
  - Hash table chain length

---

# 📁 Project Structure

.
├── benchmark.py
├── analyze.py
├── structures.py
├── results.csv
├── insertion_time.png
├── search_time.png
├── tree_height.png
├── report.md
└── README.md

---

# ⚙️ Requirements

pip install pandas matplotlib seaborn

---

# ▶️ How to Run

1. Run Benchmark
python benchmark.py

2. Analyze Results
python analyze.py

---

# 📊 Dataset Details

Sizes:
- 10^3, 10^4, 10^5

Input types:
- Random → average case
- Sorted → worst case for BST
- Adversarial → forces collisions in hash table

---

# 📈 Key Observations

- BST:
  - Fast for random input
  - Degrades to O(n) for sorted input

- Red-Black Tree:
  - Maintains O(log n) performance
  - Stable across all inputs

- Hash Table:
  - O(1) average performance
  - Slows down with many collisions

---

# ⚠️ Notes

- BST sorted case for large datasets (10^5) is skipped due to very slow runtime (O(n^2))
- Hash table adversarial input may significantly increase search time

---

# 📄 Report

See report.md for full analysis, tables, and plots.

---

# ✅ Summary

This project demonstrates how:
- Input patterns affect performance
- Balanced trees outperform regular BSTs
- Hash tables are fast but sensitive to collisions
