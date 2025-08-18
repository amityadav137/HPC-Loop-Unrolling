
# HPC Loop Unrolling Optimization

This repository contains a simple implementation of the loop unrolling optimization technique using Python and NumPy. It is designed as part of a high-performance computing (HPC) coursework assignment to demonstrate how loop control overhead can be minimized for better performance.

## Objective

To compare the performance between:
- A standard loop that processes each array element individually
- An optimized loop using manual loop unrolling that processes four elements per iteration

## Benchmark Results

```
Normal Loop Time   ≈ 0.4348 seconds  
Unrolled Loop Time ≈ 0.3787 seconds  
```

Performance gain of approximately **13%** with loop unrolling.

## Requirements

- Python 3.8+
- NumPy

## How to Run

1. Clone the repository:
    ```bash
    git clone https://github.com/amityadav137/HPC-Loop-Unrolling.git
    cd HPC-Loop-Unrolling
    ```

2. Run the script:
    ```bash
    python loop_unrolling_demo.py
    ```

## Screenshots

- VS Code implementation
- Console benchmark results

## References

- Chen et al., 2020. *An Empirical Study of HPC Performance Bugs*.
- NumPy Documentation: https://numpy.org/doc/
- Intel Optimization Techniques: https://software.intel.com

---
