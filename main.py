import os
import sys
from collections import deque


def shortest(rows, r, c):
    # plain BFS over the flattened grid; first time we pop E is optimal
    grid = "".join(rows)
    start = grid.find("S")
    goal = grid.find("E")
    if start < 0 or goal < 0:
        return -1
    dist = [-1] * (r * c)
    dist[start] = 0
    q = deque([start])
    while q:
        cur = q.popleft()
        if cur == goal:
            return dist[cur]
        x, y = divmod(cur, c)
        for nx, ny in ((x - 1, y), (x + 1, y), (x, y - 1), (x, y + 1)):
            if 0 <= nx < r and 0 <= ny < c:
                nb = nx * c + ny
                if dist[nb] < 0 and grid[nb] != "#":
                    dist[nb] = dist[cur] + 1
                    q.append(nb)
    return -1


def solve(data):
    tokens = data.split()
    if not tokens:
        return ""
    t = int(tokens[0])
    i = 1
    out = []
    for _ in range(t):
        if i + 1 >= len(tokens):
            break
        r, c = int(tokens[i]), int(tokens[i + 1])
        i += 2
        rows = tokens[i:i + r]
        i += r
        out.append(str(shortest(rows, r, c)))
    return "\n".join(out) + "\n"


def main():
    if os.path.isdir("/input"):
        names = [f for f in os.listdir("/input") if f.endswith(".in")]
        if names:
            os.makedirs("/output", exist_ok=True)
            for name in names:
                with open("/input/" + name) as fh:
                    result = solve(fh.read())
                with open("/output/" + name[:-3] + ".out", "w") as fh:
                    fh.write(result)
            return
    sys.stdout.write(solve(sys.stdin.read()))


if __name__ == "__main__":
    main()
