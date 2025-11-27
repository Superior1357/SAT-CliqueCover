# Clique cover solver

    Clique cover solver finds a minimum clique cover of a given undirected graph. 

## Libraries
networkx==3.5 \
[networkx](https://networkx.org/en/)
## Execution
The script should be working on UNIX systems. 
The SAT solver used is [Glucose 4.2.1](https://github.com/audemard/glucose).

Basic usage (executed in CliqueCoverVapl directory in sat_project_venv):
```    
python3 clique_cover_app.py [-h] [-o OUTPUT] [-s SOLVER] [-v {0,1}] [-t TABLE] [-i INFO]
```
Command line options:

* `-h`, `--help` : show this help message and exit
* `-o`, `--output OUTPUT` : Output path for CNF DIMACS, default: output_files/last_cnf.cnf
* `-s`, `--solver SOLVER` : The glucose SAT solver exe to be used, default: exes/glucose
* `-v`, `--verb {0,1}` : Verbosity of the SAT solver used, default: 1
* `-t`, `--table TABLE` : Output path for statistics table, default: output_files/table.txt
* `-i`, `--info INFO` : Output path for sat solver output, default: output_files/sat_solver_output.txt

The input and the problem solution are passed via standard input and standard output, see [User documentation](docs/user_docs.md).
## Examples
[Long execution time example](examples/input_longprocessing_example.txt)
(be patient, it lasts for about 80 seconds, see [Table](examples/long_processing_table.txt)) \
[Almost full graph example](examples/input_almost_full_graph.txt) \
[Full graph example](examples/input_full_graph.txt) \
[No edge graph example](examples/input_no_edge_graph.txt)

Example:
```python3 clique_cover_app.py -s exes/glucose  <examples/input_full_graph.txt```

## Documentation

[User documentation](docs/user_docs.md) \
[Problem description](docs/problem_description.md) \
[Solution description](docs/solution_description.md) - CNF creation \
[Programmer's documentation](docs/programmer_docs.md) - variable encoding