maze = [
    [0, 0, 0, 0, 0],
    [0, 1, 1, 1, 0],
    [0, 0, 0, 1, 0],
    [1, 1, 0, 1, 0],
    [0, 0, 0, 0, 0]
]
sr = 0
sc = 0
gr = 4
gc = 4
n = len(maze)
m = len(maze[0])
stack = [[sr, sc, 0]]
maze[sr][sc] = 1
ans = -1
while len(stack) > 0:
    cur = stack.pop()
    r = cur[0]
    c = cur[1]
    d = cur[2]
    if r == gr and c == gc:
        ans = d
        break
    if r - 1 >= 0 and maze[r - 1][c] == 0:
        maze[r - 1][c] = 1
        stack.append([r - 1, c, d + 1])
    if r + 1 < n and maze[r + 1][c] == 0:
        maze[r + 1][c] = 1
        stack.append([r + 1, c, d + 1])
    if c - 1 >= 0 and maze[r][c - 1] == 0:
        maze[r][c - 1] = 1
        stack.append([r, c - 1, d + 1])
    if c + 1 < m and maze[r][c + 1] == 0:
        maze[r][c + 1] = 1
        stack.append([r, c + 1, d + 1])
if ans != -1:
    print("Path found. Steps:", ans)
else:
    print("No path found")