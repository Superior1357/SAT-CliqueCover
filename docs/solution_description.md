# Solution description

## Idea

### Key observation
    A clique cover of a graph G may be seen as a graph coloring of the complement graph of G, 
    the graph on the same vertex set that has edges between non-adjacent vertices of G.
    Like clique covers, graph colorings are partitions of the set of vertices,
    but into subsets with no adjacencies (independent sets) rather than cliques.
    A subset of vertices is a clique in G if and only if it is an independent set in the complement of G,
    so a partition of the vertices of G is a clique cover of G if and only if it is a coloring of the complement of G.

### Solution
    Find the minimal coloring of the complement graph of G. Then form cliques from vertices of the same color.
    (a color equals a clique)

## Solution using a SAT solver

### Steps
- create G' = the complement graph of G
- find a minimal coloring of G' using a SAT solver
- form cliques = sets of equally colored vertices

### Minimal coloring of G'
- Let G' = (V, E')
- Let $n = \lvert V \rvert$

#### Variables
- COLOR: Let $v \in V$ be a vertex and $i \in \{1,...,k\}; k \in N$ a color. 
COLOR(v,i) represents that $v$ has color $i$.
#### Constraints
- Every vertex has a color:
$$
\displaylines {
  (COLOR(v_1, 1) \vee COLOR(v_1, 2) \vee ... \vee COLOR(v_1, k)) \wedge \\
  (COLOR(v_2, 1) \vee COLOR(v_2, 2) \vee ... \vee COLOR(v_2, k)) \wedge \\
... \\
  (COLOR(v_n, 1) \vee COLOR(v_n, 2) \vee ... \vee COLOR(v_n, k))
}
$$
- Every vertex has at most one color:
$$\displaylines { (COLOR(v_1, 1) \implies (\neg COLOR(v_1, 2) \wedge \neg COLOR(v_1, 3)... \neg COLOR(v_1, k))) \wedge \\
  (COLOR(v_1, 2) \implies (\neg COLOR(v_1, 1) \wedge \neg COLOR(v_1, 3) \wedge ... \wedge \neg COLOR(v_1, k))) \wedge \\
... \\
  (COLOR(v_1, k) \implies (\neg COLOR(v_1, 1) \wedge \neg COLOR(v_1, 2) \wedge ... \wedge \neg COLOR(v_1, k-1))) \wedge \\
  (COLOR(v_2, 1) \implies (\neg COLOR(v_2, 2) \wedge ...)) \wedge \\
... \\
  (COLOR(v_n, k) \implies (\neg COLOR(v_n, 1) \wedge ... \wedge \neg COLOR(v_n, k-1)))
}
$$
- Two neighboring vertices have different colors
// TODO: wouldnt be the pure problem easier to solve? - e.g. less constraints?
