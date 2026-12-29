# 261: Valid tree Graph - https://neetcode.io/problems/valid-tree/question?list=neetcode150

# Given n nodes labeled from 0 to n - 1 and a list of undirected edges (each edge is a pair of nodes), write a function to check whether these edges make up a valid tree.

################################### Examples ###################################

# Example 1:
# Input: n = 5, edges = [[0,1],[0,2],[0,3],[1,4]]
# Output: true

# Example 2:
# Input: n = 5, edges = [[0,1],[1,2],[2,3],[1,3],[1,4]]
# Output: false

################################### Solution ###################################

class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        # valid tree means not cycles 
        visited = set()
        adj = {}
        for i in range(n):
            adj[i] = list()

        for source, dest in edges:
            adj[source].append(dest)
            adj[dest].append(source)

        def dfs(node, parent):
            
            visited.add(node)
            for i in adj[node]:
                if i == parent:
                    continue

                if i in visited:
                    return False

                if not dfs(i, node):
                    return False
            return True
        
       
        if dfs(i,-1) == False:
            return False
            
        return len(visited) == n