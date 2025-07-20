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
    return terms

def solve_recurrence(relation, initial_conditions, n):
    if relation not in ['fibonacci', 'arithmetic', 'geometric', 'factorial']:
        raise ValueError("Unsupported recurrence relation.")
    return compute_terms(relation, initial_conditions, n)

def compute_recurrence(relation, initial_conditions, n_terms):
    # Example: relation is a function, initial_conditions is a list
    seq = initial_conditions[:]
    for i in range(len(initial_conditions), n_terms):
        seq.append(relation(seq, i))
    return seq
