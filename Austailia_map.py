states = ['WA', 'NT', 'Q', 'SA', 'NSW', 'V', 'T']
colors = ['Red', 'Green', 'Blue']


neighbors = {
    'WA': ['NT', 'SA'],
    'NT': ['WA', 'SA', 'Q'],
    'SA': ['WA', 'NT', 'Q', 'NSW', 'V'],
    'Q': ['NT', 'SA', 'NSW'],
    'NSW': ['SA', 'Q', 'V'],
    'V': ['SA', 'NSW'],
    'T': []
}


def is_valid(state, color, assignment):
    for neighbor in neighbors[state]:
        if neighbor in assignment and assignment[neighbor] == color:
            return False
    return True


def backtracking(assignment):
    if len(assignment) == len(states):
        return assignment
    

    for state in states:
        if state not in assignment:
            for color in colors:
                if is_valid(state, color, assignment):
                    assignment[state] = color
                    result = backtracking(assignment)
                    if result:
                        return result
                    del assignment[state]
            return None


solution = backtracking({})
print("Map Coloring Solution:")
print(solution)