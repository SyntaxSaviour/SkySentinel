from collections import deque
import heapq

def bfs(grid_map, start, goal):
    queue = deque()
    queue.append((start, [start]))
    visited = set()
    visited.add(start)
    rows, cols = grid_map.shape

    while queue:
        current, path = queue.popleft()

        if current == goal:
            return (path, len(visited))

        row, col = current
        for dr, dc in [(-1,0),(1,0),(0,-1),(0,1)]:
            neighbour = (row + dr, col + dc)
            nr, nc = neighbour
            if (0 <= nr < rows and 0 <= nc < cols
                    and neighbour not in visited
                    and grid_map[nr][nc] != 1):
                visited.add(neighbour)
                queue.append((neighbour, path + [neighbour]))

    return (None, len(visited))  # no path found


def dfs(grid_map, start, goal):
    stack = [(start, [start])]
    visited = set()
    visited.add(start)
    rows, cols = grid_map.shape

    while stack:
        current, path = stack.pop()

        if current == goal:
            return (path, len(visited))

        row, col = current
        for dr, dc in [(-1,0),(1,0),(0,-1),(0,1)]:
            neighbour = (row + dr, col + dc)
            nr, nc = neighbour
            if (0 <= nr < rows and 0 <= nc < cols
                    and neighbour not in visited
                    and grid_map[nr][nc] != 1):
                visited.add(neighbour)
                stack.append((neighbour, path + [neighbour]))

    return (None, len(visited))  # no path found


def astar(grid_map, start, goal):
    def heuristic(a, b):
        return abs(a[0] - b[0]) + abs(a[1] - b[1])  # Manhattan distance

    heap = []
    heapq.heappush(heap, (0, start, [start]))
    visited = set()
    g_costs = {start: 0}
    rows, cols = grid_map.shape

    while heap:
        f_cost, current, path = heapq.heappop(heap)

        if current in visited:
            continue
        visited.add(current)

        if current == goal:
            return (path, len(visited))

        row, col = current
        for dr, dc in [(-1,0),(1,0),(0,-1),(0,1)]:
            neighbour = (row + dr, col + dc)
            nr, nc = neighbour
            if (0 <= nr < rows and 0 <= nc < cols
                    and neighbour not in visited
                    and grid_map[nr][nc] != 1):
                new_g = g_costs[current] + 1
                if neighbour not in g_costs or new_g < g_costs[neighbour]:
                    g_costs[neighbour] = new_g
                    f = new_g + heuristic(neighbour, goal)
                    heapq.heappush(heap, (f, neighbour, path + [neighbour]))

    return (None, len(visited))  # no path found