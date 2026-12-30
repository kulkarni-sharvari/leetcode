# 547. Number of Provinces - https://leetcode.com/problems/number-of-provinces/description/

# There are n cities. Some of them are connected, while some are not. If city a is connected directly with city b, and city b is connected directly with city c, then city a is connected indirectly with city c.

# A province is a group of directly or indirectly connected cities and no other cities outside of the group.

# You are given an n x n matrix isConnected where isConnected[i][j] = 1 if the ith city and the jth city are directly connected, and isConnected[i][j] = 0 otherwise.

# Return the total number of provinces.

################################### Examples ###################################

# Example 1:
# Input: isConnected = [[1,1,0],[1,1,0],[0,0,1]]
# Output: 2

# Example 2:
# Input: isConnected = [[1,0,0],[0,1,0],[0,0,1]]
# Output: 3

################################### Solution ###################################

class Solution:
    def findCircleNum(self, isConnected: List[List[int]]) -> int:
        visited = set()
        n = len(isConnected)
        total = 0

        def dfs(node):
            if node in visited:
                return

            visited.add(node)

            for idx in range(n):
                if idx not in visited and isConnected[node][idx] == 1:
                    dfs(idx)
                

            

        for i in range(n):
            if i not in visited:
                dfs(i)
                total +=1
        
        return total
    
################################## Complexity ##################################

# Time complexity: O(V^2)
# Space complexity: O(V)