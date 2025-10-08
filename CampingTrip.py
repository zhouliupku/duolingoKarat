from collections import defaultdict

def sightseeing(trails, attractions):
    graph = defaultdict(list)
    for i, (a, b) in enumerate(trails):
        graph[a].append((b, i))
        graph[b].append((a, i))

    target = set(attractions)
    start, end = "Parking Lot", "Campsite"

    def dfs(node, visited_edges, seen):
        # 成功条件
        if node == end and target.issubset(seen):
            return True

        for nei, edge_id in graph[node]:
            if edge_id not in visited_edges:
                visited_edges.add(edge_id)
                if nei in target:
                    seen.add(nei)
                if dfs(nei, visited_edges, seen):
                    return True
                    # 回溯
                visited_edges.remove(edge_id)
                seen.discard(nei)
        return False

    return dfs(start, set(), set())

trails1 = [
    ["Beaver Dam", "Frozen Ocean"],
    ["Beaver Dam", "Frozen Ocean"],
    ["Parking Lot", "Beaver Dam"],
    ["Parking Lot", "Liberty Lake"],
    ["Beaver Dam", "Campsite"],
    ["Eel Weir", "Campsite"],
    ["Eel Weir", "Campsite"],
]

print(sightseeing(trails1, ["Frozen Ocean"]))             # ✅ True
print(sightseeing(trails1, ["Liberty Lake", "Beaver Dam"])) # ❌ False
print(sightseeing(trails1, ["Eel Weir"]))                 # ✅ True

trails2 = [
    ["Mason's Cabin", "Liberty Lake"],
    ["Parking Lot", "Mill Falls"],
    ["Mason's Cabin", "Jeremy's Bay"],
    ["Eel Weir", "Hardwood Forest"],
    ["Outdoor Theater", "Campsite"],
    ["Jeremy's Bay", "Horseshoe Falls"],
    ["Mason's Cabin", "Parking Lot"],
    ["Mason's Cabin", "Liberty Lake"],
    ["Mill Falls", "Horseshoe Falls"],
    ["Mill Falls", "Eel Weir"],
    ["Hardwood Forest", "Campsite"],
    ["Eel Weir", "Outdoor Theater"],
    ["Liberty Lake", "Mason's Cabin"]
]
# Test 1
attractions2_1 = ["Jeremy's Bay", "Mason's Cabin", "Outdoor Theater"]
print(sightseeing(trails2, attractions2_1))  # ✅ True

# Test 2
attractions2_2 = ["Outdoor Theater", "Eel Weir", "Hardwood Forest"]
print(sightseeing(trails2, attractions2_2))  # ❌ False

# Test 3
attractions2_3 = ["Liberty Lake"]
print(sightseeing(trails2, attractions2_3))  # ✅ True

# Test 4
attractions2_4 = ["Horseshoe Falls", "Eel Weir"]
print(sightseeing(trails2, attractions2_4))  # ✅ True
