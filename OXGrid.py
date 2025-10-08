from collections import deque
import copy

def flip_to_all_X(board):
    m, n = len(board), len(board[0])

    def flip(board, i, j):
        """返回翻转 (i, j) 及上下左右后得到的新棋盘"""
        new_board = [row[:] for row in board]  # 深拷贝
        dirs = [(0,0), (1,0), (-1,0), (0,1), (0,-1)]
        for dx, dy in dirs:
            x, y = i + dx, j + dy
            if 0 <= x < m and 0 <= y < n:
                new_board[x][y] = 'O' if new_board[x][y] == 'X' else 'X'
        return new_board

    def is_all_X(board):
        return all(cell == 'X' for row in board for cell in row)

    start = tuple(tuple(row) for row in board)
    goal = tuple(tuple('X' for _ in range(n)) for _ in range(m))

    q = deque([(start, [])])
    visited = {start}

    while q:
        state, path = q.popleft()
        if state == goal:
            return path

        # 遍历所有可翻的格子
        for i in range(m):
            for j in range(n):
                next_board = flip([list(r) for r in state], i, j)
                next_state = tuple(tuple(r) for r in next_board)
                if next_state not in visited:
                    visited.add(next_state)
                    q.append((next_state, path + [(i, j)]))

    return None

board = [
    ['O', 'O', 'O'],
    ['O', 'O', 'O'],
    ['O', 'O', 'O']
]

print(flip_to_all_X(board))
