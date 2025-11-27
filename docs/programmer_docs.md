# Programmer documentation

## Input reading and transformation

### Input
[Input format](input_format.md)

## Glucose usage

### Encoding and decoding DIMACS CNF format

#### Variable encoding
Every variable is encoded as follows:
$CLIQUE(v_i, l) = (i-1) * k + l$

This is definite since
- $l \in \{1, ..., k\}$ 
- $i \in \{1, ..., n\}$ 
- $CLIQUE(v_i, l) \in \{1,...,k * n\}$
- all variables $\in \{1, ..., k*n\}$ exist
- there are no more possibilities

#### Variable decoding
Let's have $a = CLIQUE(v_i, l)$: \
$l = (a \mod k) \iff (a \mod k) \not = 0$ \
$l = k \iff (a \mod k) = 0$ <br>

$i = (a - l) / k + 1$

#### 
