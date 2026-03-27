# Empirical Analysis of Search Structures: Report

## 1. Introduction
This report compares the performance of three fundamental search structures: Binary Search Trees (BST), Red-Black Trees (RBT), and Hash Tables. We evaluate them on datasets of sizes $10^3, 10^4,$ and $10^5$ with three input patterns: random, sorted, and adversarial.

## 2. Theoretical Complexity

| Structure | Insert (Avg) | Search (Avg) | Insert (Worst) | Search (Worst) | Space |
| :--- | :--- | :--- | :--- | :--- | :--- |
| BST | O(log n) | O(log n) | O(n) | O(n) | O(n) |
| RBT | O(log n) | O(log n) | O(log n) | O(log n) | O(n) |
| Hash Table | O(1) | O(1) | O(n) | O(n) | O(n) |

## 3. Implementation Approach
The Binary Search Tree (BST) was implemented using a standard recursive structure with left and right child pointers. No balancing mechanism was applied.

The Red-Black Tree (RBT) was implemented as a self-balancing binary search tree using node coloring (red/black) and rotations (left and right rotations) to maintain balance after insertions.

The Hash Table was implemented using separate chaining, where each bucket stores a list of elements. Collisions were handled by appending elements to the corresponding chain.

All structures support Insert(x) and Search(x). Tree height was measured for BST and RBT, while average chain length and collisions were recorded for the hash table.

## 4. Experimental Setup
All experiments were conducted using Python on a machine with [your CPU] and [your RAM].

Execution time was measured using a high-resolution timer. Each experiment was executed once due to time constraints, and results were recorded in seconds.

For large inputs (n = 10^5), BST with sorted input was skipped due to its O(n^2) behavior, which leads to excessive runtime in Python.

## 5. Dataset Design
Three types of input datasets were generated:

1. Random Input: Random integers uniformly distributed.
2. Sorted Input: Increasing order sequence, representing worst-case for BST.
3. Adversarial Input:
   - For BST: Same as sorted input.
   - For Hash Table: Keys designed to collide into the same bucket to maximize chain length.

Dataset sizes used were n = 10^3, 10^4, and 10^5.

## 6. Empirical Results

### Performance Summary (Size 10,000)

| Structure | Pattern | Insert Time (s) | Search Time (s) | Height / Avg Chain |
| :--- | :--- | :--- | :--- | :--- |
| BST | Random | 0.020 | 0.014 | 33 |
| BST | Sorted | 7.281 | 7.885 | 9999 |
| RBT | Random | 0.026 | 0.014 | 15 |
| RBT | Sorted | 0.026 | 0.013 | 23 |
| Hash | Random | 0.003 | 0.002 | 0.99 |
| Hash | Adversarial | 0.002 | 0.951 | 99.01 |

> [!NOTE]
> BST performance on sorted/adversarial input for $10^5$ size was skipped as it reached $O(n^2)$ complexity, estimated to take over 10 minutes.

### Visualizations
![Insertion Time](file:///c:/Users/User/Downloads/Algo%20assignment%203/insertion_time.png)
![Search Time](file:///c:/Users/User/Downloads/Algo%20assignment%203/search_time.png)
![Tree Height](file:///c:/Users/User/Downloads/Algo%20assignment%203/tree_height.png)

## 7. Analysis

### Binary Search Tree (BST)
- **Empirical Match:** Yes. As predicted, BST height reached $N-1$ for sorted input (9999 for $N=10000$). This led to $O(n)$ search time, causing the total benchmark to hit $O(n^2)$ for insertion of $n$ elements.
- **Random Case:** Height was logarithmic ($\approx 40$ for $10^5$), matching $O(\log n)$ theory.

### Red-Black Tree (RBT)
- **Empirical Match:** Yes. RBT maintained a height of 23 for $10,000$ elements even with sorted input (compared to 9999 for BST). Search times remained consistent across all patterns.

### Hash Table
- **Empirical Match:** Yes. Average search time was extremely low ($O(1)$) for random data. In the adversarial case where keys were forced into the same bucket (Average Chain Length = 99), search time increased by nearly 500x.

## 8. Conclusion
The empirical results closely align with theoretical expectations. BST is efficient for random data but highly vulnerable to sorted input. Red-Black Trees offer guaranteed logarithmic performance at the cost of slight overhead in insertions. Hash Tables provide the best average-case performance but can degrade under poor hash distributions.
