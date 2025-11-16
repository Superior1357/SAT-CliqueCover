# Programmer documentation

## Input reading and transformation

### Input
The first line is a positive integer only. It represents vertex count (indexed from 1 to this number)

Each line begins with a number (optionally followed by a colon).
Until a newline, all the following numbers represent vertices forming and edge with the vertex at the line
beginning. 

Invalid token (out of range vertex index, invalid character) raises an error.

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
Let's have $a = CLIQUE(v_i, l)$: <br>
$l = (a \mod k) \iff (a \mod k) \not = 0$ <br>
$l = k \iff (a \mod k) = 0$ <br>

$i = (a - l) / k + 1$

#### 
