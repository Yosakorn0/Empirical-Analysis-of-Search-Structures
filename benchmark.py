import time
import random
import sys
import csv
from structures import BinarySearchTree, RedBlackTree, HashTable

# Increase recursion depth for deep BSTs
sys.setrecursionlimit(200000)

def generate_datasets(size):
    # Random
    random_data = [random.randint(0, size * 10) for _ in range(size)]
    
    # Sorted
    sorted_data = sorted(random_data)
    
    # Adversarial
    # For BST: Sorted is already adversarial (O(n))
    # For Hash Table: We need keys that collide. 
    # Since our HashTable size defaults to size (or proportional), we can use multiples.
    # We'll handle Hash Table adversarial separately in the benchmark loop if needed, 
    # but for now, let's just use the same data and see how it behaves with a fixed size.
    # Actually, let's create a specifically bad one for Hash Table.
    return {
        "random": random_data,
        "sorted": sorted_data,
        "adversarial_bst": sorted_data,
        "adversarial_hash": [i * 101 for i in range(size)] # 101 is the default table size
    }

def benchmark():
    sizes = [1000, 10000, 100000]
    results = []
    
    # Write header
    with open("results.csv", "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["Structure", "Size", "Pattern", "InsertTime", "SearchTime", "Height", "AvgChainLength"])

    for size in sizes:
        print(f"Benchmarking size: {size}")
        datasets = generate_datasets(size)
        size_results = []
        
        for pattern, data in datasets.items():
            # Skip BST O(n^2) cases for large sizes
            if size >= 100000 and pattern in ["sorted", "adversarial_bst"]:
                print(f"Skipping BST {pattern} for size {size} (O(n^2) too slow in Python)")
                continue
                
            if pattern == "adversarial_hash" and size > 10000:
                print(f"Skipping large adversarial hash for size {size} to avoid extreme slowdown")
                continue
                
            # BST
            bst = BinarySearchTree()
            start = time.time()
            for x in data:
                bst.insert(x)
            bst_insert_time = time.time() - start
            
            start = time.time()
            for x in data:
                bst.search(x)
            bst_search_time = time.time() - start
            bst_height = bst.get_height()
            
            size_results.append(["BST", size, pattern, bst_insert_time, bst_search_time, bst_height, "N/A"])

            # RBT
            rbt = RedBlackTree()
            start = time.time()
            for x in data:
                rbt.insert(x)
            rbt_insert_time = time.time() - start
            
            start = time.time()
            for x in data:
                rbt.search(x)
            rbt_search_time = time.time() - start
            rbt_height = rbt.get_height()
            
            size_results.append(["RBT", size, pattern, rbt_insert_time, rbt_search_time, rbt_height, "N/A"])

            # Hash Table
            ht_size = 10007 if size <= 10000 else 100003
            if pattern == "adversarial_hash":
                ht = HashTable(size=101)
            else:
                ht = HashTable(size=ht_size)
                
            start = time.time()
            for x in data:
                ht.insert(x)
            ht_insert_time = time.time() - start
            
            start = time.time()
            for x in data:
                ht.search(x)
            ht_search_time = time.time() - start
            ht_stats = ht.get_stats()
            
            size_results.append(["Hash", size, pattern, ht_insert_time, ht_search_time, "N/A", ht_stats["avg_chain_length"]])

        # Append small batch to result file
        with open("results.csv", "a", newline="") as f:
            writer = csv.writer(f)
            writer.writerows(size_results)

if __name__ == "__main__":
    benchmark()
