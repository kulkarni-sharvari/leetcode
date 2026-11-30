# 200. Number of Islands - https://leetcode.com/problems/number-of-islands/description/

# Given an m x n 2D binary grid grid which represents a map of '1's (land) and '0's (water), return the number of islands.

# An island is surrounded by water and is formed by connecting adjacent lands horizontally or vertically. You may assume all four edges of the grid are all surrounded by water.

################################### Examples ###################################
 
# Example 1:
# Input: grid = [
#   ["1","1","1","1","0"],
#   ["1","1","0","1","0"],
#   ["1","1","0","0","0"],
#   ["0","0","0","0","0"]
# ]
# Output: 1

# Example 2:
# Input: grid = [
#   ["1","1","0","0","0"],
#   ["1","1","0","0","0"],
#   ["0","0","1","0","0"],
#   ["0","0","0","1","1"]
# ]
# Output: 3

################################### Solution ###################################

class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:

        ROWS, COLS = len(grid), len(grid[0])

        visited = set()
        island = 0

        def backtracking(row, col):
            if row<0 or row>=ROWS or col<0 or col>=COLS or (row,col) in visited or grid[row][col] == "0":
                return
            if grid[row][col] == "1":
                visited.add((row,col))
            backtracking(row+1,col)
            backtracking(row-1,col)
            backtracking(row,col+1)
            backtracking(row,col-1)

        

        for i in range(ROWS):
            for j in range(COLS):
                if grid[i][j] == "1" and (i,j) not in visited:
                    backtracking(i,j)
                    island+=1
                    visited.add((i,j))
        
        return island
        