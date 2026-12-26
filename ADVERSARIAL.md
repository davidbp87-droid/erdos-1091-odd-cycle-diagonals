# Adversarial review (second implementation / objections)

- Objection: d(G) via subsets assumes diagonals = e(G[S])-|S|.
  Resolution: for a Hamiltonian cycle on S, its |S| cycle edges are
  in G[S] and every other edge of G[S] is a diagonal of that cycle;
  conversely every odd cycle arises this way. Permutation enumeration
  (n≤11) agrees: wheel 2, Grötzsch 9.
- Objection: corollary for ≤11 vertices rests on Chvátal uniqueness,
  not recomputed. Declared as dependence in README/SUBMISSION.
- Objection: Clebsch construction (4-bit strings, adjacent iff Hamming
  distance 1 or 4) might not be Clebsch. Resolution: claims are about
  the explicit edge list in data/graphs.json (16v, 40e, triangle-free,
  χ=4, d=20 all machine-checked), whatever its name.
- Negative control: wheel d≠3 asserted in verify.py.
