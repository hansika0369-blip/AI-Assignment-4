
def print_board(board):
    for i in range(9):
        if i % 3 == 0 and i != 0:
            print("- - - - - - - - - - -")
        
        for j in range(9):
            if j % 3 == 0 and j != 0:
                print("|", end=" ")
            
            print(board[i][j], end=" ")
        print()

def find_empty(board):
    for i in range(9):
        for j in range(9):
            if board[i][j] == 0:
                return i, j
    return None


def is_valid(board, row, col, num):
    

    for i in range(9):
        if board[row][i] == num:
            return False
    

    for i in range(9):
        if board[i][col] == num:
            return False
    

    start_row = row - row % 3
    start_col = col - col % 3
    
    for i in range(3):
        for j in range(3):
            if board[start_row + i][start_col + j] == num:
                return False
    
    return True


def sudoku_csp(board):
    
    empty = find_empty(board)
    
    if not empty:
        return True
    
    row, col = empty
    
    for num in range(1, 10):
        if is_valid(board, row, col, num):
            board[row][col] = num
            
            if sudoku_csp(board):
                return True
            
            board[row][col] = 0      
    return False



board = []

print("Enter Sudoku (use 0 for empty cells):")

for i in range(9):
    row = list(map(int, input(f"Enter row {i+1}: ").split()))
    board.append(row)

print("\nOriginal Sudoku:\n")
print_board(board)

if sudoku_csp(board):
    print("\nSolved Sudoku:\n")
    print_board(board)
else:
    print("No solution exists")