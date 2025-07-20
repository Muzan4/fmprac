import math

def hanoiMoves(n):
    if n == 1:
        return 1
    else:
        return 2*hanoiMoves(n-1)+1
    
def fibonacci(n):
    if n <= 0:
        return 0
    elif n == 1:
        return 1
    else:
        return fibonacci(n - 1) + fibonacci(n - 2)

def arithmetic_sequence(a, d, n):
    return a + (n - 1) * d

def geometric_sequence(a, r, n):
    return a * (r ** (n - 1))

def factorial(n):
    if n == 0 or n == 1:
        return 1
    else:
        return n * factorial(n - 1)

def catalan_number(n):
    return math.comb(2 * n, n) // (n + 1)

def catalan_series(n_terms):
    return [catalan_number(i) for i in range(n_terms)]

def compute_terms(relation, initial_conditions, n):
    terms = initial_conditions[:]
    for i in range(len(initial_conditions), n):
        if relation == 'fibonacci':
            terms.append(fibonacci(i))
        elif relation == 'arithmetic':
            terms.append(arithmetic_sequence(initial_conditions[0], initial_conditions[1], i + 1))
        elif relation == 'geometric':
            terms.append(geometric_sequence(initial_conditions[0], initial_conditions[1], i + 1))
        elif relation == 'factorial':
            terms.append(factorial(i))
        elif relation == 'catalan':
            # For catalan, ignore initial_conditions and compute catalan series
            catalan_terms = catalan_series(n)
            terms = catalan_terms
            break
    return terms

def solve_recurrence(relation, initial_conditions, n):
    if relation not in ['fibonacci', 'arithmetic', 'geometric', 'factorial', 'catalan','towerofhanoi']:
        raise ValueError("Unsupported recurrence relation.")
    if relation == 'factorial':
        if len(initial_conditions) != 1:
            raise ValueError("Factorial requires exactly one input number.")
        return factorial(initial_conditions[0])
    if relation == 'towerofhanoi':
        if len(initial_conditions) != 1:
            raise ValueError("Tower of Hanoi requires exactly one input (number of disks).")
        return hanoiMoves(initial_conditions[0])
    return compute_terms(relation, initial_conditions, n)

def compute_recurrence(relation, initial_conditions, n_terms):
    # Example: relation is a function, initial_conditions is a list
    seq = initial_conditions[:]
    for i in range(len(initial_conditions), n_terms):
        seq.append(relation(seq, i))
    return seq

def test_factorial():
    print("Testing factorial function and compute_terms for factorial relation:")
    n = 10
    initial_conditions = []
    terms = compute_terms('factorial', initial_conditions, n)
    print(f"Factorial terms for n={n}: {terms}")

if __name__ == "__main__":
    test_factorial()
