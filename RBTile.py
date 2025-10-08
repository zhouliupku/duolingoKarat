from copy import deepcopy

def validMoves(start, end):
    start = tuple(start)
    end = tuple(end)
    n = len(start)
    
    visited = set()
    path = []
    res = []

    def dfs(state):
        if state in visited:
            return False
        visited.add(state)
        path.append(list(state))

        if state == end:
            res.extend(path)
            return True

        # generate next valid moves
        for i in range(n):
            if state[i] == 'R':
                # Move right 1 step
                if i + 1 < n and state[i + 1] == '_':
                    new = list(state)
                    new[i], new[i + 1] = '_', 'R'
                    if dfs(tuple(new)):
                        return True
                # Jump over one tile
                if i + 2 < n and state[i + 1] == 'B' and state[i + 2] == '_':
                    new = list(state)
                    new[i], new[i + 2] = '_', 'R'
                    if dfs(tuple(new)):
                        return True

            elif state[i] == 'B':
                # Move left 1 step
                if i - 1 >= 0 and state[i - 1] == '_':
                    new = list(state)
                    new[i], new[i - 1] = '_', 'B'
                    if dfs(tuple(new)):
                        return True
                # Jump over one tile
                if i - 2 >= 0 and state[i - 1] == 'R' and state[i - 2] == '_':
                    new = list(state)
                    new[i], new[i - 2] = '_', 'B'
                    if dfs(tuple(new)):
                        return True
        
        path.pop()
        return False

    dfs(start)
    return res if res else None

start_1 = ['R', '_', 'B', 'B']
end_1 = ['B', '_', 'B', 'R']
print(validMoves(start_1, end_1))

start_2 = ['R', 'R', '_']
end_2 = ['_', 'R', 'R']
print(validMoves(start_2, end_2))