# Data

SARS-CoV-2 genome sequences used in this project, downloaded from NCBI.

| | Dataset 1 | Dataset 2 |
|---|---|---|
| File | `data_sequence.fasta` | `dataset2_multiple_sars_cov2.fasta` |
| Content | Reference genome (MN908947.3, Wuhan-Hu-1) | 200 complete genomes |
| Records | 1 | 200 |
| Total bases | 29,903 | 5,963,225 |
| Valid bases (A, C, G, T) | 29,903 | 5,816,337 |
| `N` bases | 0 | 146,804 |
| Other ambiguity codes | 0 | 84 |
| Sequence length | 29,903 | 29,479 to 29,903 |
| GC content (of valid bases) | 37.97% | 37.93% |

## Sources

- **Dataset 1:** [NCBI Nucleotide, MN908947](https://www.ncbi.nlm.nih.gov/nuccore/MN908947)
- **Dataset 2:** [NCBI Virus search](https://www.ncbi.nlm.nih.gov/labs/virus/vssi/#/virus?SeqType_s=Nucleotide&VirusLineage_ss=Severe%20acute%20respiratory%20syndrome%20coronavirus%202,%20taxid:2697049&Completeness_s=complete&HostLineage_ss=Homo%20sapiens%20(human),%20taxid:9606), filtered to SARS-CoV-2, complete nucleotide sequences, human host

The Dataset 2 link is a live search, so its results change over time. The accession number at the start of each FASTA header identifies the exact records used. Most are labelled United Kingdom (98) or USA (87).

## How the data is used

- **Dataset 1:** correctness tests and the main benchmarks. Inputs of 100,000, 1,000,000 and 10,000,000 bases are **synthetic**: the genome is repeated and about 1% of bases are changed.
- **Dataset 2:** a supplementary experiment on real genomes (35, 100 and 200 genomes; k = 7 and 21), with no tiling or artificial mutation.

## Preprocessing

The files are stored unprocessed. The notebook converts sequences to upper case and splits them at any character other than A, C, G and T. No k-mer spans an ambiguous base or two records.

## Reference

Wu, F. et al. (2020). A new coronavirus associated with human respiratory disease in China. *Nature*, 579, 265–269.
