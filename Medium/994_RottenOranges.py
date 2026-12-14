# 994: Rotten Oranges - https://leetcode.com/problems/rotting-oranges/description/

# You are given an m x n grid where each cell can have one of three values:

# 0 representing an empty cell,
# 1 representing a fresh orange, or
# 2 representing a rotten orange.
# Every minute, any fresh orange that is 4-directionally adjacent to a rotten orange becomes rotten.

# Return the minimum number of minutes that must elapse until no cell has a fresh orange. If this is impossible, return -1.

################################### Examples ###################################

# Example 1:
# Input: grid = [[2,1,1],[1,1,0],[0,1,1]]
# Output: 4

# Example 2:
# Input: grid = [[2,1,1],[0,1,1],[1,0,1]]
# Output: -1
# Explanation: The orange in the bottom left corner (row 2, column 0) is never rotten, because rotting only happens 4-directionally.

# Example 3:
# Input: grid = [[0,2]]
# Output: 0
# Explanation: Since there are already no fresh oranges at minute 0, the answer is just 0.

################################### Solution ###################################

class Solution:
    def orangesRotting(self, grid: list[list[int]]) -> int:

        ROWS = len(grid)
        COLS = len(grid[0])
        q = deque()
        seen = set()
        fresh = 0

        # This a BFS problem because it asks for minimum number of minutes.
        def bfs(x, y):
            nonlocal fresh
            if (
                x < 0
                or x >= ROWS
                or y < 0
                or y >= COLS
                or (x, y) in seen
                or grid[x][y] == 0
            ):
                return
            q.append([x, y])
            seen.add((x, y))
            if grid[x][y] == 1:
                fresh -= 1

        # 1. find positions of the rotten oranges.
        for i in range(ROWS):
            for j in range(COLS):
                if grid[i][j] == 2:
                    q.append([i, j])
                    seen.add((i, j))
                if grid[i][j] == 1:
                    fresh += 1

        minutes = 0
        while q and fresh > 0:
            for i in range(len(q)):
                r, c = q.popleft()
                grid[r][c] = 2
                bfs(r + 1, c)
                bfs(r - 1, c)
                bfs(r, c + 1)
                bfs(r, c - 1)
            minutes += 1

        if fresh == 0:
            return minutes
        else:
            return -1
