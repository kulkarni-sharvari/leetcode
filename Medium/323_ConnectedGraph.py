# Number of Connected Components in an Undirected Graph - https://neetcode.io/problems/count-connected-components/question?list=neetcode150

# You have an undirected graph of n nodes labeled from 0 to n - 1. You are given an integer n and an array edges where edges[i] = [aᵢ, bᵢ] indicates that there is an edge between aᵢ and bᵢ in the graph.

# Return the number of connected components in the graph.

################################### Examples ###################################

# Example 1:
# Input:
# n = 5, edges = [[0,1],[1,2],[3,4]]
# Output: 2

# Example 2:
# Input:
# n = 5, edges = [[0,1],[1,2],[2,3],[3,4]]
# Output: 1

################################### Solution ###################################

class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        visited = set()
        adj = {}
        total = 0

        for i in range(n):
            adj[i] = []
        
        for s,d in edges:
            adj[s].append(d)
            adj[d].append(s)

        def dfs(node):
            if node in visited:
                return
            
            visited.add(node)

            for neighbour in adj[node]:
                if neighbour not in visited:
                    dfs(neighbour)
        
        for i in range(n):
            if i not in visited:
                dfs(i)
                total+=1

        return total