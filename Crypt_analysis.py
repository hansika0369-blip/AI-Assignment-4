

letters = ['S','E','N','D','M','O','R','Y']
assignment = {}


def is_valid():
    if len(set(assignment.values())) < len(assignment.values()):
        return False

    if 'S' in assignment and assignment['S'] == 0:
        return False
    if 'M' in assignment and assignment['M'] == 0:
        return False

    if len(assignment) == 8:
        S = assignment['S']
        E = assignment['E']
        N = assignment['N']
        D = assignment['D']
        M = assignment['M']
        O = assignment['O']
        R = assignment['R']
        Y = assignment['Y']

        send  = 1000*S + 100*E + 10*N + D
        more  = 1000*M + 100*O + 10*R + E
        money = 10000*M + 1000*O + 100*N + 10*E + Y

        return send + more == money

    return True


def solve(index):
    if index == len(letters):
        return True

    letter = letters[index]

    for digit in range(10):
        assignment[letter] = digit

        if is_valid():
            if solve(index + 1):
                return True

        del assignment[letter]

    return False



if solve(0):
    print("Solution Found:\n")
    for k in assignment:
        print(k, "=", assignment[k])

    S,E,N,D,M,O,R,Y = [assignment[l] for l in letters]

    send  = 1000*S + 100*E + 10*N + D
    more  = 1000*M + 100*O + 10*R + E
    money = 10000*M + 1000*O + 100*N + 10*E + Y

    print("\nSEND  =", send)
    print("MORE  =", more)
    print("MONEY =", money)
else:
    print("No solution")