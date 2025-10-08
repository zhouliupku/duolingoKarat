def traverse_genres_backtrack(arr):
    m, n = len(arr), len(arr[0])
    all_genres = set(g for row in arr for g in row)
    target_count = len(all_genres)

    res = None

    def dfs(cd, track, seen, path):
        nonlocal res
        # 找到完整路径
        if len(seen) == target_count:
            res = path[:]
            return True

        for next_cd in range(m):
            for delta in (-1, 1):
                next_track = track + delta
                if 0 <= next_track < n:
                    next_genre = arr[next_cd][next_track]
                    if next_genre not in seen:
                        # 修改状态
                        seen.add(next_genre)
                        path.append((next_cd, next_track))
                        # 深入递归
                        if dfs(next_cd, next_track, seen, path):
                            return True
                        # 回溯状态
                        path.pop()
                        seen.remove(next_genre)
        return False

    start_genre = arr[0][0]
    dfs(0, 0, {start_genre}, [(0, 0)])
    return res

arr = [
  ["pop", "rock", "jazz"],
  ["blues", "metal", "pop"],
  ["rock", "classical", "blues"]
]


print(traverse_genres_backtrack(arr))
