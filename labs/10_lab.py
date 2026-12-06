# Artificial Intelligence
# Lab 10

# A.1 board is a list of lists
'''
board = [
    ['x', '_', 'o'],
    ['_', 'x', 'o'],
    ['_', '_', 'x']
]
print(board[0])
print(board[1][1])
print(board[2][2])

for row in board:
    print(row)
'''
# A.2 A chained comparison
'''
row = ['x', 'x', 'x']
print(row[0] == row[1] == row[2])
print(row[0] == row[1] and row[1] == row[2])

row2 = ['x', 'x', 'o']
print(row2[0] == row2[1] == row2[2])

# A.3 Make a move, then undo it
board = [['_', '_'], ['_', '_']]

board[0][1] = 'x'  # make a move
print(board)

board[0][1] = '_'  # undo the move
print(board)
'''
# A.4 Keeping a running best value
'''
import math

scores = [4, 9, 2, 7]
bestMin = math.inf
bestMax = - math.inf
for score in scores:
    currentMin = min(bestMin, score)
    currentMax = max(bestMax,score)

    if currentMin < bestMin:
        bestMin = currentMin

    if currentMax > bestMax:
        bestMax = currentMax

print("Maximum:", bestMax)
print("Minimum:", bestMin)
'''
# C.1 Activity 1 — The evaluation function
def evaluate(board):
    score = 0

    # Check the rows
    for row in range(3):
        if board[row][0] == board[row][1] == board[row][2]:
            if board[row][0] == 'x':
                score = 10

            if board[row][0] == 'o':
                score = -10

    # Check the columns
    for col in range(3):
        if board[0][col] == board[1][col] == board[2][col]:
            if board[0][col] == 'x':
                score = 10

            if board[0][col] == 'o':
                score = -10

    # Check the two diagonals
    if (board[0][0] == board[1][1] == board[2][2]) or (board[0][2] == board[1][1] == board[2][0]):
        if board[1][1] == 'x':
            score = 10

        if board[1][1] == 'o':
            score = -10

    return score

'''
board = [
    ['x', '_', 'o'],
    ['_', 'x', 'o'],
    ['_', '_', 'x']
]

value = evaluate(board)
print("The value of this board is", value)
'''
# C.2 Activity 2 — A Tic-Tac-Toe player
import math

def isMovesLeft(board):
    for row in range(3):
        for col in range(3):
            if board[row][col] == '_':
                return True

    return False

def minmax(board, depth, isMAX):
    if evaluate(board) == 10 or evaluate(board) == -10:
        return evaluate(board)

    if not isMovesLeft(board):
        return evaluate(board)
    else:
        if isMAX:
            best = - math.inf
            for row in range(3):
                for col in range(3):
                    if board[row][col] == '_':
                        board[row][col] = 'x'
                        best = max(best, minmax(board, depth + 1, False))

                        board[row][col] = '_'
            return best
        else:
            best = math.inf
            for row in range(3):
                for col in range(3):
                    if board[row][col] == '_':
                        board[row][col] = 'o'
                        best = min(best, minmax(board, depth + 1, True))

                        board[row][col] = '_'
            return best

def bestMove(board):
    bestVal = -1000
    bestMove = (-1, -1)
    for row in range(3):
        for col in range(3):
            if board[row][col] == '_':
                board[row][col] = 'x'
                moveVal = minmax(board, 0, False)
                board[row][col] = '_'
                if moveVal > bestVal:
                    bestMove = (row, col)
                    bestVal = moveVal

    print("The value of the best Move is:", bestVal)
    return bestMove

board = [
    ['x', 'o', 'x'],
    ['o', 'o', 'x'],
    ['_', '_', '_']
]

best = bestMove(board)
print("The Optimal Move is:")
print("Row:", best[0], "Column:", best[1])

MAX, MIN = 1000, -1000

def minmax2(depth, nodeIndex, maximizingPlayer, values, alpha, beta):
    if depth == 3:
        return values[nodeIndex]

    if maximizingPlayer:
        best= MIN
        for i in range(0, 2):
            current = minmax2(depth + 1, nodeIndex * 2 + i, False, values, alpha, beta)
            best = max(best, current)
            alpha = max(best, alpha)
            if beta <= alpha:
                break
        return best
    else:
        best = MAX
        for i in range(0, 2):
            current = minmax2(depth + 1, nodeIndex * 2 + i, True, values, alpha, beta)
            best = min(best, current)
            beta = min(best, beta)
            if beta <= alpha:
                break
        return best

values = [3, 5, 6, 9, 1, 2, 0, -1]
print("The optimal value is:", minmax2(0, 0, True, values, MIN, MAX))