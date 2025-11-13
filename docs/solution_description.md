# Solution description

## Encoding
- Let G = (V, E)
- Let $n = \lvert V \rvert$

### Variables
- CLIQUE(v, i) - vertex v belongs in clique i $(v \in V; i \in \{1, ..., k\})$
### Constraints
1. Every vertex is in a clique:
$$
\displaylines {
  (CLIQUE(v_1, 1) \vee CLIQUE(v_1, 2) \vee ... \vee CLIQUE(v_1, k)) \wedge \\
  (CLIQUE(v_2, 1) \vee CLIQUE(v_2, 2) \vee ... \vee CLIQUE(v_2, k)) \wedge \\
... \\
  (CLIQUE(v_n, 1) \vee CLIQUE(v_n, 2) \vee ... \vee CLIQUE(v_n, k))
}
$$
2. Every vertex is at most in one clique:
$$\displaylines { (CLIQUE(v_1, 1) \implies (\neg CLIQUE(v_1, 2) \wedge \neg CLIQUE(v_1, 3)... \neg CLIQUE(v_1, k))) \wedge \\
  (CLIQUE(v_1, 2) \implies (\neg CLIQUE(v_1, 1) \wedge \neg CLIQUE(v_1, 3) \wedge ... \wedge \neg CLIQUE(v_1, k))) \wedge \\
... \\
  (CLIQUE(v_1, k) \implies (\neg CLIQUE(v_1, 1) \wedge \neg CLIQUE(v_1, 2) \wedge ... \wedge \neg CLIQUE(v_1, k-1))) \wedge \\
  (CLIQUE(v_2, 1) \implies (\neg CLIQUE(v_2, 2) \wedge ...)) \wedge \\
... \\
  (CLIQUE(v_n, k) \implies (\neg CLIQUE(v_n, 1) \wedge ... \wedge \neg CLIQUE(v_n, k-1)))
}
$$
3. If there's not an edge between two vertices, they can't be in the same clique: <br>
Let $v_i, v_j, v_u, v_w$ be 4 different vertices (just an example). <br>
Let there not be edges \{$v_i$, $v_j$\} and {$v_u$, $v_w$} (that for all pairs of different vertices not connected by an edge):
$$
\displaylines {
... \\
(\neg CLIQUE(v_i, 1) \vee \neg CLIQUE(v_j, 1)) ... \wedge (\neg CLIQUE(v_i, k) \vee \neg CLIQUE(v_j, k)) \wedge \\
(\neg CLIQUE(v_u, 1) \vee \neg CLIQUE(v_w, 1)) ... \wedge (\neg CLIQUE(v_u, k) \vee \neg CLIQUE(v_w, k)) \wedge \\
...
}
$$
### Convert constraints to CNF
Constraints 1. and 3. are already in CNF. The program has to convert constraint 2 only.

#### Second constraint conversion
First, we convert every line into a disjunction: <wb>
$$\displaylines { \neg CLIQUE(v_1, 1) \vee (\neg CLIQUE(v_1, 2) \wedge \neg CLIQUE(v_1, 3)... \neg CLIQUE(v_1, k))) \wedge \\
  ( \neg CLIQUE(v_1, 2) \vee (\neg CLIQUE(v_1, 1) \wedge \neg CLIQUE(v_1, 3) \wedge ... \wedge \neg CLIQUE(v_1, k))) \wedge \\
... \\
  ( \neg CLIQUE(v_1, k) \vee (\neg CLIQUE(v_1, 1) \wedge \neg CLIQUE(v_1, 2) \wedge ... \wedge \neg CLIQUE(v_1, k-1))) \wedge \\
  ( \neg CLIQUE(v_2, 1) \vee (\neg CLIQUE(v_2, 2) \wedge ...)) \wedge \\
... \\
  ( \neg CLIQUE(v_n, k) \vee (\neg CLIQUE(v_n, 1) \wedge ... \wedge \neg CLIQUE(v_n, k-1)))
}
$$
Then for every line (example shown on first line): <wb>
$(\neg CLIQUE(v_1, 1) \vee \neg CLIQUE(v_1, 2)) \wedge (\neg CLIQUE(v_1, 1) \vee \neg CLIQUE(v_1, 3)... 
\wedge (\neg CLIQUE(v_1, 1) \vee \neg CLIQUE(v_1, k))$

Then the whole second constraint converts to:
$$
\displaylines {(\neg CLIQUE(v_1, 1) \vee \neg CLIQUE(v_1, 2)) \wedge (\neg CLIQUE(v_1, 1) \vee \neg CLIQUE(v_1, 3)... 
\wedge (\neg CLIQUE(v_1, 1) \vee \neg CLIQUE(v_1, k)) \wedge \\
(\neg CLIQUE(v_1, 2) \vee \neg CLIQUE(v_1, 3)) \wedge (\neg CLIQUE(v_1, 2) \vee \neg CLIQUE(v_1, 4)... 
\wedge (\neg CLIQUE(v_1, 2) \vee \neg CLIQUE(v_1, k)) \wedge \\
... \\
(\neg CLIQUE(v_2, 1) \vee \neg CLIQUE(v_2, 2)) \wedge (\neg CLIQUE(v_2, 1) \vee \neg CLIQUE(v_2, 3)... 
\wedge (\neg CLIQUE(v_2, 1) \vee \neg CLIQUE(v_2, k)) \wedge \\
... \\
(\neg CLIQUE(v_n, k-1) \vee \neg CLIQUE(v_n, k))
}
$$

### Call SAT solver and see whether it's satisfiable
see [programmer documentation](programmer_docs.md)