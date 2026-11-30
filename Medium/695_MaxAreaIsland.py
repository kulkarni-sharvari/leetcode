# 695 - Max Area of Island: https://leetcode.com/problems/max-area-of-island/description/

# You are given an m x n binary matrix grid. An island is a group of 1's (representing land) connected 4-directionally (horizontal or vertical.) You may assume all four edges of the grid are surrounded by water.

# The area of an island is the number of cells with a value 1 in the island.

# Return the maximum area of an island in grid. If there is no island, return 0.

################################### Examples ###################################

# Example 1:
# Input: grid = [[0,0,1,0,0,0,0,1,0,0,0,0,0],[0,0,0,0,0,0,0,1,1,1,0,0,0],[0,1,1,0,1,0,0,0,0,0,0,0,0],[0,1,0,0,1,1,0,0,1,0,1,0,0],[0,1,0,0,1,1,0,0,1,1,1,0,0],[0,0,0,0,0,0,0,0,0,0,1,0,0],[0,0,0,0,0,0,0,1,1,1,0,0,0],[0,0,0,0,0,0,0,1,1,0,0,0,0]]
# Output: 6
# Explanation: The answer is not 11, because the island must be connected 4-directionally.

# Example 2:
# Input: grid = [[0,0,0,0,0,0,0,0]]
# Output: 0

################################### Solution ###################################


from collections import deque


class Solution:

    def maxAreaOfIsland(self, grid: list[list[int]]) -> int:
        ROWS, COLS = len(grid), len(grid[0])

        maxArea = 0
        visited = set()

        def dfs(r, c):
            q = deque()
            q.append((r, c))
            visited.add((r, c))
            area = 1
            while q:
                row, col = q.popleft()

                if (
                    (row + 1 >= 0 and row + 1 < ROWS)
                    and (row + 1, col) not in visited
                    and grid[row + 1][col] == 1
                ):
                    area += 1
                    visited.add((row + 1, col))
                    q.append((row + 1, col))

                if (
                    (row - 1 >= 0 and r - 1 < ROWS)
                    and (row - 1, col) not in visited
                    and grid[row - 1][col] == 1
                ):
                    area += 1
                    visited.add((row - 1, col))
                    q.append((row - 1, col))

                if (
                    (col >= 0 and col + 1 < COLS)
                    and (row, col + 1) not in visited
                    and grid[row][col + 1] == 1
                ):
                    area += 1
                    visited.add((row, col + 1))
                    q.append((row, col + 1))

                if (
                    (col - 1 < COLS and col - 1 >= 0)
                    and (row, col - 1) not in visited
                    and grid[row][col - 1] == 1
                ):
                    area += 1
                    visited.add((row, col - 1))
                    q.append((row, col - 1))

            return area

        for i in range(ROWS):
            for j in range(COLS):
                if grid[i][j] == 1 and (i, j) not in visited:
                    area = dfs(i, j)
                    visited.add((i, j))
                    maxArea = max(area, maxArea)

        return maxArea
