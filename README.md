# Erdős #1091 — odd-cycle diagonals in small K4-free 4-chromatic graphs

## Problem and status (not untouched)

Erdős problem #1091: must a K4-free graph with chromatic number 4
contain an odd cycle with at least two diagonals? Yes (Voss 1982;
Larson 1979 for one diagonal). The pentagonal wheel shows three
diagonals are not guaranteed. The generalisation (f(r)→∞ diagonals
when every ≤r-vertex subgraph is 3-colourable) was answered negatively
in 2026 by an internal OpenAI model (≤10 diagonals; Alexeev et al.,
arXiv:2604.06609). This package is a finite exact computation around
the sharp bound 2; no complete-solution or prize claim.

Define d(G) = maximum, over all odd cycles C of G, of the number of
diagonals (chords) of C present in G. Voss + wheel: min d(G)=2 over
K4-free χ(G)=4 graphs. We compute d for the smallest triangle-free
(⇒K4-free) χ=4 graphs and contrast with the wheel.

## Result

| graph | n | edges | triangles | χ | d(G) |
|-------|---|-------|-----------|---|------|
| pentagonal wheel W5 | 6 | 10 | 0 | 4 | **2** |
| Grötzsch/Mycielski | 11 | 20 | 0 | 4 | **9** |
| Clebsch (folded 5-cube) | 16 | 40 | 0 | 4 | **20** |

Corollary (using Chvátal 1974: the Grötzsch graph is the unique
triangle-free 4-chromatic graph on ≤11 vertices — dependence
declared): every triangle-free χ=4 graph on ≤11 vertices has
d(G)=9; in particular none attains the Voss bound d=2, which the
wheel (with triangles) attains. Witness cycles are in
`data/graphs.json`.

## Method

`python3 code/verify.py` (stdlib only) checks each graph from its edge
list: triangle/K4 counts, χ=4 (explicit 4-colouring + exhaustive
non-3-colourability), and d(G) by two independent implementations:
(i) permutation enumeration of odd cycles (n≤11);
(ii) subset method: for odd S with a Hamiltonian cycle, diagonals
= e(G[S])-|S|, maximised over S via Hamiltonian-cycle DP (all graphs).
Negative control included.

## Novelty check (2026-12-26, before computing; rechecked by values)

OEIS by description/values: no sequence for d(G) of these graphs
located (Mycielski vertex counts A083329 are a different quantity).
Zenodo/DataCite by problem number and erdosproblemaday Dec-2026
claims: none located for #1091. Chvátal/Goedgebeur catalogue
literature declared. Negative searches are not a priority proof.
