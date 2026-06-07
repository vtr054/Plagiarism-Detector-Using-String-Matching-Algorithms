# Coding Interview Preparation Guide: String Matching Algorithms

This guide is designed to help you prepare for technical interviews for Software Developer, Backend Developer, DSA, and Text Processing roles using this **Plagiarism Detector** project as your case study.

---

## 1. Core Algorithmic Time & Space Complexity

During an interview, you must be prepared to detail the exact time and space complexity of the algorithms you implemented.

| Algorithm | Preprocessing Time | Search Time (Worst) | Search Time (Average) | Auxiliary Space | Key Advantage / Use Case |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Naive Search** | $O(1)$ | $O(N \cdot M)$ | $O(N)$ | $O(1)$ | Simple to implement; highly efficient for very small patterns or random alphabets. |
| **Knuth-Morris-Pratt (KMP)** | $O(M)$ | $O(N + M)$ | $O(N + M)$ | $O(M)$ | Guaranteed linear time. Never backtracks in the text. Ideal for streaming data. |
| **Rabin-Karp** | $O(M)$ | $O(N \cdot M)$ | $O(N + M)$ | $O(1)$ | Excels at searching multiple patterns simultaneously using hashing. |

*Where $N$ is the length of the text, and $M$ is the length of the pattern.*

---

## 2. Deep Dive: Knuth-Morris-Pratt (KMP)

### Q1: Why does KMP perform better than the Naive algorithm?
**Answer:** The Naive algorithm resets the comparison cursor back in the text whenever a mismatch is encountered, resulting in redundant comparisons. KMP avoids this backtracking by precomputing a **Longest Prefix Suffix (LPS)** table for the pattern. When a mismatch occurs, KMP uses the LPS table to determine the next position in the pattern to check, keeping the text search pointer ($i$) moving strictly forward.

### Q2: Walk me through the LPS table computation.
**Answer:** The LPS table tracks the length of the longest proper prefix of the pattern that is also a suffix for every substring `pattern[0...i]`.
- We use two pointers: `length` (points to the end of the matching prefix) and `i` (iterates through the pattern from index 1).
- If `pattern[i] == pattern[length]`, we increment `length`, store it in `lps[i]`, and increment `i`.
- If there is a mismatch:
  - If `length != 0`, we backtrack `length` to `lps[length - 1]` (testing a smaller prefix).
  - If `length == 0`, we set `lps[i] = 0` and increment `i`.

---

## 3. Deep Dive: Rabin-Karp

### Q3: What is a Rolling Hash, and why is it used in Rabin-Karp?
**Answer:** A rolling hash is a hash function where the hash value of a sliding window is calculated in $O(1)$ constant time based on the hash value of the previous window.
Instead of computing the hash from scratch for every window of length $M$ (which would take $O(M)$ time), Rabin-Karp uses a polynomial rolling hash:
$$H_{\text{new}} = (d \cdot (H_{\text{old}} - T[i] \cdot d^{M-1}) + T[i+M]) \pmod q$$
By doing basic arithmetic, we subtract the exiting character's value and add the entering character's value, allowing us to slide the window in $O(1)$ time.

### Q4: How do you handle hash collisions?
**Answer:** Because we apply modulo arithmetic ($\pmod q$), two completely different strings can yield the exact same hash value. This is called a **spurious hit (collision)**.
In our implementation, we resolve this by performing a **character-by-character validation** if and only if the hash values match. This maintains the algorithm's correctness, making it a Monte Carlo or Las Vegas style adaptation depending on validation.

### Q5: How do alphabet size ($d$) and modulo ($q$) affect Rabin-Karp?
**Answer:** 
- The alphabet size $d$ is the radix of our number system (typically 256 for ASCII strings).
- The prime number $q$ should be chosen to be as large as possible (e.g., $10^9 + 7$ or similar) to minimize collisions while fitting within the range of standard integer types to prevent arithmetic overflow.

---

## 4. Real-World Plagiarism Detection & System Design

### Q6: What are the limitations of sentence-by-sentence exact string matching?
**Answer:** 
1. **Synonym Substitution**: If a writer replaces a few words with synonyms, the exact matching will fail.
2. **Sentence Restructuring / Reordering**: Rearranging clauses (e.g., changing passive voice to active) changes the character sequences, escaping detection.
3. **Active Paraphrasing**: Modern generative AI can re-write full sections.

### Q7: How would you extend this project to handle structural or semantic plagiarism?
**Answer:**
1. **N-gram Shingling**: Instead of splitting by sentence boundaries, segment text into overlapping character or word n-grams (e.g., 5-grams). This captures local sequence similarities even if sentence structures change.
2. **Jaccard Similarity / Cosine Similarity**: Build word-frequency vectors (TF-IDF) or bag-of-words sets and compute the mathematical overlap.
3. **Semantic Embeddings**: Convert sentences into vector representations using pre-trained sentence transformer models (e.g., BERT) and compute cosine similarity between vectors. This flags sentences with different words but identical meanings.

### Q8: How would you scale this system to scan a student's submission against millions of web pages?
**Answer:**
Running KMP or Rabin-Karp against millions of live pages in real-time is too slow ($O(N)$ lookup where $N$ is the size of the internet).
Instead, we would build a system design architecture containing:
1. **Web Crawler & Document Indexer**: Continuously crawls and indexes web documents.
2. **Inverted Index**: Builds an inverted index mapping significant n-grams or keywords to their originating documents.
3. **MinHash and Locality-Sensitive Hashing (LSH)**: Computes compact document fingerprints. LSH helps quickly query and retrieve the top-100 most similar candidate documents in $O(1)$ average time.
4. **Detailed Comparison**: Once candidate documents are retrieved, run KMP or Rabin-Karp on those specific files to highlight the copied text blocks.
