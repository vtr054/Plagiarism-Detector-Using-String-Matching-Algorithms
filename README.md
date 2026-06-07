# 🔍 Plagiarism Detector Using String Matching Algorithms

[![Python Version](https://img.shields.io/badge/python-3.8%2B-blue.svg)](https://www.python.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](https://opensource.org/licenses/MIT)
[![DSA Course Project](https://img.shields.io/badge/DSA-Course%20Project-orange.svg)]()
[![Platform Compatibility](https://img.shields.io/badge/Platform-Windows%20%7C%20macOS%20%7C%20Linux-lightgrey.svg)]()

An industry-ready Data Structures & Algorithms (DSA) portfolio project implementing a high-performance **Plagiarism Detector** in Python. This tool parses, preprocesses, and analyzes documents for similarity by executing custom implementations of **Naive**, **Knuth-Morris-Pratt (KMP)**, and **Rabin-Karp** string matching algorithms from scratch.

Designed for students and developers seeking to showcase core DSA mastery, string search optimization, file handling, and terminal reporting to prospective recruiters in Software Engineering, Backend Development, and EdTech domains.

---

## 1️⃣ Project Overview & Problem Statement

### The Problem
With the rapid expansion of academic content, online publishing, and open-source code repositories, manual integrity verification is impossible. Plagiarism degrades the value of academic credentials, breaches copyrights, and impacts search engine rankings through duplicate content penalties.

### The Solution
This project implements a local, high-efficiency plagiarism analysis engine. It segments submitted documents into sentence patterns, preprocesses them to eliminate structural noise (capitalization, punctuation, spacing), and searches for matching segments inside a reference document corpus. 

### Core Workflow
```
[Original Document] ────► [Read & Clean Text] ──┐
                                               ▼
[Submitted Document] ───► [Extract Sentences] ──┼─► [String Match Engine] ──► [Score & Report]
                                               ▲   (Naive / KMP / Rabin-Karp)
[Algorithm Selection] ─────────────────────────┘
```

---

## 2️⃣ Project Architecture & Algorithm Explanations

### System Flowchart

```mermaid
graph TD
    A[Original Document] --> B[Read & Preprocess Full String]
    C[Submitted Document] --> D[Split into Sentence Patterns]
    B --> E[String Match Engine]
    D --> E
    E --> F{Select Algorithm}
    F -->|Naive| G[Naive Substring Search]
    F -->|KMP| H[KMP using LPS Array]
    F -->|Rabin-Karp| I[Rabin-Karp using Rolling Hash]
    G --> J[Collect Start Indices]
    H --> J
    I --> J
    J --> K[Compute Similarity %]
    K --> L[Generate Colored Console Breakdown]
    K --> M[Save detailed outputs/report.txt]
```

### Algorithmic Breakdown

#### 1. Naive String Matching (Baseline)
Compares the pattern characters to all possible substrings of the text. It slides the pattern one shift at a time.
- **Worst-case Time Complexity**: $O(N \cdot M)$ where $N$ is text length and $M$ is pattern length.
- **Drawback**: Frequently backtracks and repeats character comparisons.

#### 2. Knuth-Morris-Pratt (KMP) Algorithm
Eliminates redundant backtracking by computing a **Longest Prefix Suffix (LPS)** table for the pattern. The LPS array determines how many characters can be skipped upon mismatch.
- **Time Complexity**: $O(N + M)$ guaranteed linear search time.
- **Key Advantage**: The search pointer in the reference text never moves backwards.

#### 3. Rabin-Karp Algorithm
Uses a **Polynomial Rolling Hash** to map substrings of the text to numerical values. If window hashes match, it verifies characters to prevent spurious collisions.
- **Hash Function**: $H = (d \cdot H_{\text{prev}} + \text{char}) \pmod q$
- **Time Complexity**: $O(N + M)$ average, $O(N \cdot M)$ worst case.
- **Key Advantage**: Efficiently scans for multiple patterns simultaneously by mapping rolling hash values.

---

## 3️⃣ Folder Structure

```
Plagiarism-Detector-String-Matching/
│
├── documents/            # Sample documents to run simulations
│   ├── original.txt      # Reference original text document
│   └── submitted.txt     # Student submission containing plagiarized parts
│
├── src/                  # Modular source code
│   ├── __init__.py       # Makes src a package
│   ├── preprocessing.py  # Text cleansing, case folding, and sentence segmentation
│   ├── matcher.py        # Custom DSA Algorithms (Naive, KMP, Rabin-Karp)
│   ├── reporter.py       # Metrics engine and visual/text output generation
│   └── utils.py          # Safe file loading with multiple encodings
│
├── outputs/              # Destination folder for generated reports
│   └── comparison_report.txt
│
├── docs/                 # Documentation & Interview Preparation guides
│   └── interview_prep.md # Tailored coding interview questions and answers
│
├── README.md             # Repository landing page and demonstration
├── requirements.txt      # Project dependencies (colorama)
└── main.py               # Main CLI program runner
```

---

## 4️⃣ Installation & Setup

### Prerequisites
- **Python 3.8+** installed.

### Step-by-Step Guide

#### 1. Create Directory and Activate Virtual Environment
**On Windows:**
```powershell
# Create project folder
mkdir Plagiarism-Detector-String-Matching
cd Plagiarism-Detector-String-Matching

# Setup Virtual Environment
python -m venv venv
.\venv\Scripts\activate
```

**On macOS/Linux:**
```bash
# Create project folder
mkdir Plagiarism-Detector-String-Matching
cd Plagiarism-Detector-String-Matching

# Setup Virtual Environment
python3 -m venv venv
source venv/bin/activate
```

#### 2. Install Dependency
```bash
pip install -r requirements.txt
```
*(Installs `colorama` for cross-platform colored terminal outputs).*

---

## 5️⃣ How to Run the Project

Run comparisons from the root directory using the command line.

### Basic CLI Command (Default: KMP)
```bash
python main.py --original documents/original.txt --submitted documents/submitted.txt
```

### Specifying Alternative Algorithms
**Naive Matching:**
```bash
python main.py -o documents/original.txt -s documents/submitted.txt --algo naive
```

**Rabin-Karp Matching:**
```bash
python main.py -o documents/original.txt -s documents/submitted.txt --algo rabin_karp
```

### Command Line Arguments Reference
- `-o`, `--original`: Path to original document (default: `documents/original.txt`)
- `-s`, `--submitted`: Path to submitted document (default: `documents/submitted.txt`)
- `-a`, `--algo`: Algorithm to execute (`naive`, `kmp`, `rabin_karp`; default: `kmp`)
- `-out`, `--output`: Path to write the output summary file (default: `outputs/comparison_report.txt`)

---

## 6️⃣ Virtual Simulation & Expected Output

This project contains preloaded simulator files in the `documents/` folder. Here is the scenario we test:

1. **Sentence 1**: Completely original text (0% similarity).
2. **Sentence 2**: Verbatim copy of original sentence ("Data structures and algorithms...").
3. **Sentence 3**: Copy with modified capital letters and exclamation marks (normalizes and matches).
4. **Sentence 4**: Paraphrased sentence with reordered phrasing. (Illustrates structural limits of exact matching).

### Expected Terminal Output
When executing `python main.py`, the system outputs:

```text
[*] Initializing Plagiarism Detection System...
[*] Using Algorithm: KMP
[+] Successfully loaded input documents.
[*] Preprocessing reference document...
[*] Preprocessing and tokenizing student submission...
[*] Running string matching comparisons...

============================================================
 PLAGIARISM DETECTOR RESULTS
============================================================
Original File:   original.txt
Submitted File:  submitted.txt
Algorithm Used:  KMP
Execution Time:  2.553 ms
Matches Found:   3 / 12 sentences
------------------------------------------------------------
Similarity Score: 34.87% (MODERATE PLAGIARISM)
============================================================

--- SENTENCE COMPARISON BREAKDOWN ---

[ORIGINAL]    [01] We are writing a custom plagiarism checker in Python.

[PLAGIARIZED] [02] Data structures and algorithms are the foundation of computer science.
       |-- Cleaned: 'data structures and algorithms are the foundation of computer science'
       +-- Found at offset(s) in reference: [0]

[ORIGINAL]    [03] This is a very interesting assignment for our university coursework.

[ORIGINAL]    [04] To search for patterns, we can use the naive algorithm.

[ORIGINAL]    [05] However, its efficiency is poor on large texts.

[PLAGIARIZED] [06] knuth-morris-pratt is an efficient algorithm that searches for occurrences of a pattern within a text!
       |-- Cleaned: 'knuthmorrispratt is an efficient algorithm that searches for occurrences of a pattern within a text'
       +-- Found at offset(s) in reference: [729]

[ORIGINAL]    [07] It works by using an LPS table to keep track of characters.

[PLAGIARIZED] [08] By utilizing this table, the algorithm achieves a linear time complexity of O(N + M).
       |-- Cleaned: 'by utilizing this table the algorithm achieves a linear time complexity of on m'
       +-- Found at offset(s) in reference: [953]

[ORIGINAL]    [09] To run in linear time, Rabin-Karp utilizes a rolling hash.

[ORIGINAL]    [10] This is a common technique used in modern text search.

[ORIGINAL]    [11] Finally, we have tested our code on multiple files.

[ORIGINAL]    [12] The execution is fast and reliable.

============================================================

[+] Detailed report saved to: outputs/comparison_report.txt
```

---

## 7️⃣ Key Learnings & Outtakes

By reviewing, implementing, and running this project, you will demonstrate:
1. **String Manipulation & Cleansing**: Designing regular expressions to normalize strings without altering structural intent.
2. **Deterministic String Matching (KMP)**: Building state fallback tables (LPS arrays) to optimize search iterations.
3. **Rolling Hash Computations**: Developing hash updates under modulo math to achieve $O(1)$ sliding window steps.
4. **Time & Space Complexity Tradeoffs**: Benchmarking algorithmic runtimes in a controlled, data-backed environment.

For a full set of technical interview questions based on this codebase, check out the [Interview Preparation Guide](file:///c:/Users/VTR054/Documents/Projects/Diploma/DSA/Plagiarism%20Detector%20Using%20String%20Matching%20Algorithms/docs/interview_prep.md).
