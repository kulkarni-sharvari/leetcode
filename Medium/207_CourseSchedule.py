# 207 - Course Schedule - https://leetcode.com/problems/course-schedule/

# There are a total of numCourses courses you have to take, labeled from 0 to numCourses - 1. You are given an array prerequisites where prerequisites[i] = [ai, bi] indicates that you must take course bi first if you want to take course ai.

# For example, the pair [0, 1], indicates that to take course 0 you have to first take course 1.
# Return true if you can finish all courses. Otherwise, return false.

################################### Examples ###################################

# Example 1:
# Input: numCourses = 2, prerequisites = [[1,0]]
# Output: true
# Explanation: There are a total of 2 courses to take. 
# To take course 1 you should have finished course 0. So it is possible.

# Example 2:
# Input: numCourses = 2, prerequisites = [[1,0],[0,1]]
# Output: false
# Explanation: There are a total of 2 courses to take. 
# To take course 1 you should have finished course 0, and to take course 0 you should also have finished course 1. So it is impossible.

################################### Solution ###################################

class Solution:
    def canFinish(self, numCourses: int, prerequisites: list[list[int]]) -> bool:
        premap = {i:[] for i in range(numCourses)}
        visited = set()

        for crs,pre in prerequisites:
            premap[crs].append(pre)
        
        print(premap)

        def dfs(i):
            if i in visited:
                return False

            if not premap[i]:
                return True

            visited.add(i)
            for pre in premap[i]:
                if not dfs(pre):
                    return False
            visited.remove(i)
            premap[i]=[]
            return True
            



        for i in range(numCourses):
            if not dfs(i):
                return False
        
        return True