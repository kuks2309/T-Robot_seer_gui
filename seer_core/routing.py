"""Route preview over the map's path graph — pure logic, no Qt.

Moved verbatim from seer_gui.py (module-level functions).
"""

def preview_route(graph, start, goal):
    """BFS (Breadth-First Search) shortest hop path start->goal (inclusive).

    Display-only preview of the robot's likely route; returns [] if either
    endpoint is unknown or the goal is unreachable in the edge graph.
    """
    if not start or not goal or start == goal:
        return []
    from collections import deque
    prev = {start: None}
    q = deque([start])
    while q:
        node = q.popleft()
        for nxt in graph.get(node, []):
            if nxt not in prev:
                prev[nxt] = node
                if nxt == goal:
                    path = [goal]
                    while prev[path[-1]] is not None:
                        path.append(prev[path[-1]])
                    return path[::-1]
                q.append(nxt)
    return []
