# Haystack Searcher

A simple Python script that simulates the "Infinite Monkey Theorem" by generating random character sequences until a target string is found.

## Features
- **Sliding Window**: Efficiently checks for the target string as characters are generated.
- **Reproducibility**: Option to use a fixed seed for the random number generator.
- **Statistical Estimates**: Displays the probability of finding the string and the expected number of iterations.
- **Progress Logging**: Regular updates on the number of attempts and elapsed time.

## Usage
Run the script with Python:
```bash
python haystack_searcher.py
```

## Performance Note
The expected number of attempts grows exponentially with the length of the string ($N^L$, where $N$ is alphabet size and $L$ is string length). Finding a 3-character string is nearly instantaneous, while a 10-character string could take years.
