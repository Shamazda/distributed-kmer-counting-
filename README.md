# Distributed K-mer Counting Using MapReduce

**A Parallel Genomic Sequence Analysis Project Using Apache Spark (PySpark)**

## 1. Project Overview

K-mer counting finds how often each substring of length *k* appears in a DNA sequence. It is a fundamental operation in bioinformatics.

As genomic datasets grow, traditional sequential algorithms can become computationally expensive. This project explores a parallel approach to k-mer counting using the **MapReduce programming paradigm and Apache Spark (PySpark)**.

The main objective is to compare sequential and parallel implementations, evaluate their performance, and investigate how different configurations affect execution time, scalability, and memory consumption.

## 2. Project Objectives

- Implement a sequential k-mer counting algorithm using Python.
- Develop a parallel k-mer counting implementation using PySpark.
- Apply the MapReduce paradigm to distribute computational workloads.
- Compare sequential and parallel execution performance.
- Investigate the effects of different k-mer lengths and input sizes.
- Evaluate worker configurations, partitioning, and reducer optimization.
- Analyze speedup, parallel efficiency, and memory consumption.

## 3. Dataset

The primary dataset used in this project is the **SARS-CoV-2 reference genome** in FASTA format.

Dataset characteristics:
- Source: Publicly available SARS-CoV-2 reference genome.
- Format: FASTA.
- Number of reference records: 1.
- Valid nucleotide sequence length: 29,903 base pairs.
- Nucleotide alphabet: A, C, G, T.

Additional experiments were conducted using 200 real SARS-CoV-2 genomes.

Synthetic benchmark sequences derived from the reference genome were also used to evaluate performance at larger input sizes.

See [datasets/README.md](datasets/README.md) for sources and details.

## 4. Methodology

The project consists of two major implementations.

### A. Sequential K-mer Counting

The sequential implementation uses:
- Python sliding-window technique.
- `collections.Counter` for frequency calculation.
- Single-threaded execution.
- Execution-time measurement.

### B. Parallel K-mer Counting Using MapReduce

The parallel implementation uses Apache Spark (PySpark) to distribute k-mer counting operations.

The workflow consists of four main stages:

1. **Chunking:** Divide genomic sequences into smaller processing chunks while preserving boundary k-mers through overlapping regions.
2. **Map:** Extract k-mers as key-value pairs: `(k-mer, 1)` for naive counting, or `(k-mer, count)` for chunk-level counting.
3. **Shuffle:** Bring identical k-mers together.
4. **Reduce:** Aggregate the values to calculate the final frequency of each k-mer.

Two parallel counting approaches were explored:

- Naive counting.
- Chunk-level aggregation (`chunk_counter`).

The chunk-level approach performs local aggregation before the shuffle stage to reduce intermediate data.

## 5. Experimental Setup

Experiments were conducted using Kaggle's computational environment.

| Parameter | Configuration |
|---|---|
| Platform | Kaggle Notebook |
| Programming language | Python |
| Parallel framework | Apache Spark (PySpark) |
| Available logical CPUs | 4 |
| Physical CPU cores | 2 |
| Available RAM | Approximately 31 GB |
| Input sizes | 100K, 1M, 10M base pairs |
| K-mer lengths | 3, 7, 11, 21 |
| Spark workers | 1, 2, 4 |
| Benchmark repetitions | 5 |

## 6. Performance Results

The following table presents the recorded execution times for the 10-million-base-pair benchmark using chunk-level aggregation.

| K-mer length | Sequential | Spark (4 workers) |
|---|---:|---:|
| k = 3 | 2.742 s | 1.800 s |
| k = 7 | 3.018 s | 1.884 s |
| k = 11 | 3.763 s | 3.581 s |
| k = 21 | 4.116 s | 5.158 s |

### Key Observations

- Spark achieved approximately 1.52× speedup for k = 3.
- Spark achieved approximately 1.60× speedup for k = 7.
- Performance improvement was smaller for k = 11.
- Sequential execution outperformed Spark for k = 21.
- Parallel performance depends on workload characteristics and execution overhead.

All result files are in the [results](results/) folder.

## 7. Optimization Experiments

Several additional experiments were conducted to investigate performance optimization.

**Partition Optimization**
- Tested 4, 8, 16, and 32 input partitions.
- Four partitions achieved the best measured performance in the tested configuration.

**Reducer Optimization**
- Tested 2, 4, 8, 16, and 32 reducers.
- Four reducers achieved the best measured performance.

**K-mer Length Analysis**
- Evaluated k = 3, 7, 11, and 21.
- Observed increased runtime with increasing k-mer length.

**Memory Analysis**
- Compared memory consumption between sequential Python and Spark implementations.
- Observed considerably higher memory usage in Spark due to execution and framework overhead.

## 8. Real-World Dataset Validation

To extend the evaluation beyond synthetic benchmark sequences, an additional experiment was conducted using 200 real SARS-CoV-2 genomes.

Dataset characteristics:
- Number of genomes: 200.
- Total valid sequence length: Approximately 5.82 million base pairs.

Sequential and Spark implementations were compared using k = 7 and k = 21.

At 200 genomes with 4 Spark task slots, partition-level aggregation was faster than sequential Python for both k = 7 (1.09 s vs 1.69 s) and k = 21 (1.36 s vs 1.75 s). At 35 genomes, sequential Python was faster. Spark and sequential counts matched.

![Real genome experiment](results/figures/real_genomes_experiment.png)

## 9. Correctness Verification

Correctness was evaluated by comparing the k-mer frequency outputs of the sequential and parallel implementations.

The verification process included:
- Multiple k-mer lengths.
- Naive and chunk-level counting approaches.
- Chunk-boundary handling.
- Ambiguous nucleotide handling.
- Multiple FASTA records.

All recorded correctness and boundary tests passed.

## 10. Key Findings

The experimental results demonstrate that:

1. MapReduce can improve k-mer counting performance for suitable workloads.
2. Chunk-level aggregation reduces the number of pairs emitted and improved runtime at larger inputs.
3. The choice of k-mer length affects computational workload.
4. Partitioning and reducer configurations influence execution performance.
5. Spark introduces additional memory and execution overhead.
6. Parallel processing does not guarantee better performance for every input configuration.

## 11. Limitations

- Experiments were conducted on a single Kaggle machine.
- Multi-node distributed cluster execution was not evaluated.
- Only two physical CPU cores were available.
- All three main benchmark sizes (100K, 1M, 10M) were synthetic.
- Memory experiments covered selected configurations.

## 12. Technologies Used

- Python
- Apache Spark
- PySpark
- Kaggle Notebook
- Bioinformatics and FASTA sequence processing
- Pandas
- Matplotlib

## 13. How to Run the Project

The project can be executed through Kaggle Notebooks.

1. Clone or download this repository.
2. Open the notebook `notebooks/kmer_counting.ipynb` in Kaggle.
3. Attach both FASTA files from `datasets/`.
4. Set `FASTA_PATH` to the reference genome's location.
5. Execute the notebook cells sequentially.
6. Review the generated benchmark results, correctness tests, and visualizations.

For a local environment, install Python, Java and the packages in `requirements.txt`, and adjust the file paths.

## 14. Conclusion

This project demonstrates the implementation and evaluation of a MapReduce-based approach to genomic k-mer counting.

By comparing sequential Python processing with parallel execution using PySpark, the experiments highlight the potential performance benefits of parallel computation, alongside the challenges of memory consumption, data partitioning, and execution overhead.

The findings emphasize that efficient parallel genomic processing requires careful consideration of workload size, k-mer characteristics, and system configuration.

---
**Author:** Shamazda Islam

**Course:** Parallel Algorithms, Parallel, Distributed and HPC

**Project:** Distributed K-mer Counting Using MapReduce
