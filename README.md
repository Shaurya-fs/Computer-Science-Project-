# Performance Analysis of Sorting Algorithms Using Python

## Overview

This project presents a systematic performance evaluation of three classical sorting algorithms: Bubble Sort, Merge Sort, and Quick Sort. The algorithms are implemented in Python and analyzed under controlled experimental conditions to compare their execution time and memory usage.

The study extends beyond theoretical complexity by incorporating multiple input data structures, repeated benchmarking, and supplementary real-world validation. The goal is to provide a practical understanding of how algorithm performance varies with input characteristics and implementation design.

---

## Objectives

- Implement Bubble Sort, Merge Sort, and Quick Sort in Python  
- Compare execution time and memory consumption across algorithms  
- Analyze the impact of different dataset structures on performance  
- Validate results using both synthetic and real world datasets  
- Visualize performance trends for analytical interpretation  

---

## Algorithms Implemented

### Bubble Sort
Bubble Sort is an iterative comparison based algorithm that repeatedly swaps adjacent elements if they are in the wrong order. It has a worst case time complexity of O(n²).
An early termination optimization is included to improve performance on already sorted data.

### Merge Sort
Merge Sort follows a divide and conquer strategy by recursively splitting the dataset into smaller subarrays and merging them in sorted order.
It guarantees O(n log n) time complexity but requires additional memory for intermediate storage.

### Quick Sort
Quick Sort is a recursive algorithm that partitions the dataset around a pivot element. It performs efficiently in practice with an average time complexity of O(n log n).
In this implementation, additional memory is used due to list based partitioning.

---

## Methodology

### Dataset Types
The algorithms were tested on five types of synthetic datasets:
- Random data  
- Sorted data  
- Reverse sorted data  
- Nearly sorted data  
- Timestamp based data  

### Dataset Sizes
- 500  
- 1000  
- 2000  

### Performance Metrics
- Execution time measured using `time.perf_counter()`  
- Memory usage measured using `tracemalloc`  

### Experimental Setup
- Each test case was executed three times  
- Average values were recorded to reduce variability  
- Output correctness was verified using Python’s built in `sorted()` function  

### Real-World Validation
Additional experiments were conducted using a large external dataset (20,000–50,000 records) to validate trends observed in synthetic testing.

---

## System Workflow

1. Generate or load dataset  
2. Select sorting algorithm  
3. Execute sorting with performance tracking  
4. Measure execution time and memory usage  
5. Verify correctness of output  
6. Repeat runs for consistency  
7. Store results  
8. Visualize results using graphs  

---

## Results Summary

- Bubble Sort is inefficient for large unsorted datasets but performs well on already sorted inputs due to early termination  
- Merge Sort provides stable and predictable performance across all dataset types  
- Quick Sort achieves the fastest execution time in most unsorted scenarios  
- Quick Sort exhibits higher memory usage due to implementation specific design  

The results confirm theoretical expectations while highlighting the influence of input structure and implementation details on real world performance.

---

## Visual Output

The program generates graphical visualizations for:
- Execution time vs dataset size  
- Memory usage vs dataset size  
- Performance comparison across dataset types  

---

## Requirements

- Python 3.x  
- Required library:
  - matplotlib  

Install dependencies using:

```bash
pip install matplotlib





**Usage**

Run the main script:
python Sorting_Algorithms.py

The program will:
	•	Execute all benchmark tests
	•	Display results in the terminal
	•	Generate and display performance graphs

⸻

**Project Structure**
Sorting_Algorithms.py
 # Main implementation and benchmarking script

**Dataset Note**

The real world dataset is not included in this repository due to its size.
It should be downloaded separately and placed in the project directory if real world testing is required.

**Limitations**
	•	Results may vary depending on system performance and background processes
	•	Memory usage depends on Python implementation details
	•	Synthetic datasets may not fully represent real world complexity
	•	Dataset sizes are limited compared to large scale production environments

**Future Work**
	•	Extend benchmarking to larger datasets
	•	Implement additional sorting algorithms (e.g., Heap Sort, Insertion Sort)
	•	Optimize Quick Sort for in place execution
	•	Export results for further analysis
	•	Improve visualization and reporting

**Author**

Shaurya Arora
Computer Science Project (Phase 2)

⸻

**Conclusion
**
This project demonstrates that while theoretical complexity provides a strong baseline,
actual algorithm performance is influenced by input structure, implementation strategy,and system level factors.
The study provides a practical perspective on algorithm efficiency through structured experimentation.

