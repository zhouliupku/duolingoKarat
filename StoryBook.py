from collections import defaultdict

def func(choices, endings):
    graph = {c[0]: (c[1], c[2]) for c in choices}
    read_count = defaultdict(int)
    valid_storylines = []

    def dfs(page, visited_choices, path):
        if page in endings:
            valid_storylines.append(path[:])
            for p in path:
                read_count[p] += 1
            return

        if page in graph:
            for next_page in graph[page]:
                edge = (page, next_page)
                if edge not in visited_choices:
                    visited_choices.add(edge)
                    path.append(next_page)
                    dfs(next_page, visited_choices, path)
                    path.pop()
                    visited_choices.remove(edge)
        else:
            # 普通顺序翻页
            path.append(page + 1)
            dfs(page + 1, visited_choices, path)
            path.pop()

    dfs(0, set(), [])

    if not valid_storylines:
        print("No valid storylines found.")
        return -1

    print("All valid storylines:")
    for i, story in enumerate(valid_storylines, 1):
        print(f"{i}. {' -> '.join(map(str, story))}")
    print(valid_storylines)
    for k, v in read_count.items():
        print(k, v)
    page, count = max(read_count.items(), key=lambda x: x[1])
    print(f"Most read page: {page}, Reads: {count}")
    return (page, count)

endings1 = [5, 10]
choices1 = [[3, 7, 9], [9, 10, 8]]
func(choices1, endings1)



