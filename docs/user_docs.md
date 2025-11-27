# User's documentation

## Program execution
The program can be executed via a command line

### Input
The program expects the graph in [correct format](input_format.md) as standard input.

### Output 

#### Problem solution
The currently processed maximal clique count and a correct minimal clique cover are printed to standard output.

#### Additional output
Additional output files can be adjusted via program arguments, see [README.md](../README.md)
##### Created CNF
Created cnf is printed to a dedicated file, which is overwritten for every unSAT
(max clique count is incremented and new cnf is created). The last cnf, which is satisfiable, is preserved in the file.

##### SAT solver output
The whole SAT solver output (as per every run) is written to a dedicated file.

##### Table
The table contains the variable count, the clause count and the elapsed time taken by cnf creating and 
the SAT solver execution. Every line represents the execution time for a specified clique count.

### SAT solver exe
The SAT solver used is [Glucose 4.2.1](https://github.com/audemard/glucose). We expect the user to compile it on their
UNIX machine and save the exe as exes/glucose.