# 286: Island and Gates - https://neetcode.io/problems/islands-and-treasure/question?list=neetcode150

# You are given a m × n 2D grid initialized with these three possible values:

# -1 - A water cell that can not be traversed.
# 0 - A treasure chest.
# INF - A land cell that can be traversed. We use the integer 2^31 - 1 = 2147483647 to represent INF.
# Fill each land cell with the distance to its nearest treasure chest. If a land cell cannot reach a treasure chest then the value should remain INF.

# Assume the grid can only be traversed up, down, left, or right.

# Modify the grid in-place.

################################### Examples ###################################

# Example 1:
# Input: [
#   [2147483647,-1,0,2147483647],
#   [2147483647,2147483647,2147483647,-1],
#   [2147483647,-1,2147483647,-1],
#   [0,-1,2147483647,2147483647]
# ]
# Output: [
#   [3,-1,0,1],
#   [2,2,1,-1],
#   [1,-1,2,-1],
#   [0,-1,3,4]
# ]

# Example 2:
# Input: [
#   [0,-1],
#   [2147483647,2147483647]
# ]
# Output: [
#   [0,-1],
#   [1,2]
# ]

################################### Solution ###################################

class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        m = len(grid)
        n = len(grid[0])
        seen = set()
        
        # BFS because it asks for shortest distance from the treasure chest.
        def bfs(r,c):
            if (r>=m or r<0 or
                c>=n or c<0 or
                grid[r][c] == -1 or
                (r,c) in seen):
                return
            
            q.append([r,c])
            seen.add((r,c))


        q = deque()
        # 1. Get all the treasure chest rooms.
        for i in range(m):
            for j in range(n):
                if grid[i][j] == 0:
                    q.append([i,j])
                    seen.add((i,j))
        
        # 2. Go through every room adjacent to the current room.
        dist = 0
        while q:
            for i in range(len(q)):
                r,c = q.popleft()
                grid[r][c] = dist
                bfs(r+1, c)
                bfs(r-1, c)
                bfs(r, c+1)
                bfs(r, c-1)

            dist += 1
            

################################## Complexity ##################################

# Time complexity: Θ(m.n)
# Space complexity: O(1)
        