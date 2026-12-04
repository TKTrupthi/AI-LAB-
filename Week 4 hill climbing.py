
def hill_climbing(graph, values, initial_state):

    # Check initial state
    if initial_state not in graph:
        print("Invalid initial state!")
        return

    current = initial_state

    while graph[current]:

        best_neighbour = current

        # Find the best neighbour
        for neighbour in graph[current]:

            if values[neighbour] > values[best_neighbour]:
                best_neighbour = neighbour

        # Stop if no better neighbour exists
        if best_neighbour == current:
            break

        else:
            current = best_neighbour

    # Display final result
    print("Final State:", current)
    print("Final Value:", values[current])


# ============== MAIN PROGRAM ==============

test_cases = [

    # Test Case 1
    (
        "Normal hill climbing",
        {
            'A': ['B', 'C'],
            'B': ['D', 'E'],
            'C': ['F', 'G'],
            'D': [], 'E': [], 'F': [], 'G': []
        },
        {
            'A': 2, 'B': 4, 'C': 5,
            'D': 7, 'E': 6, 'F': 8, 'G': 9
        }
    ),

    # Test Case 2
    (
        "Initial state is the best state",
        {
            'A': ['B', 'C'],
            'B': [],
            'C': []
        },
        {'A': 10, 'B': 5, 'C': 7}
    ),

    # Test Case 3
    (
        "Single neighbouring state",
        {
            'A': ['B'],
            'B': []
        },
        {'A': 3, 'B': 8}
    ),

    # Test Case 4
    (
        "Local maximum",
        {
            'A': ['B', 'C'],
            'B': ['D'],
            'C': ['E'],
            'D': [],
            'E': []
        },
        {'A': 3, 'B': 8, 'C': 5, 'D': 6, 'E': 10}
    ),

    # Test Case 5
    (
        "Plateau",
        {
            'A': ['B', 'C'],
            'B': [],
            'C': []
        },
        {'A': 5, 'B': 5, 'C': 5}
    ),

    # Test Case 6
    (
        "All neighbours have lower values",
        {
            'A': ['B', 'C'],
            'B': [],
            'C': []
        },
        {'A': 9, 'B': 6, 'C': 4}
    ),

    # Test Case 7
    (
        "Multiple neighbouring states",
        {
            'A': ['B', 'C', 'D'],
            'B': [],
            'C': [],
            'D': []
        },
        {'A': 2, 'B': 5, 'C': 9, 'D': 7}
    ),

    # Test Case 8
    (
        "Initial state has no neighbours",
        {
            'A': []
        },
        {'A': 5}
    ),

    # Test Case 9
    (
        "Invalid initial state",
        {
            'A': ['B'],
            'B': []
        },
        {'A': 3, 'B': 8}
    ),

    # Test Case 10
    (
        "Local maximum versus global maximum",
        {
            'A': ['B', 'C'],
            'B': ['D'],
            'C': ['E'],
            'D': [],
            'E': []
        },
        {'A': 2, 'B': 8, 'C': 4, 'D': 6, 'E': 10}
    )
]


# Execute all 10 test cases

for i, (name, graph, values) in enumerate(test_cases, 1):

    print("\n======================================")
    print("TEST CASE", i, "-", name)
    print("======================================")

    print("Available states:", list(graph.keys()))

    initial_state = input("Enter initial state: ").upper()

    print("\nResult:")

    hill_climbing(graph, values, initial_state)


print("\n========== ALL TEST CASES COMPLETED ==========")
