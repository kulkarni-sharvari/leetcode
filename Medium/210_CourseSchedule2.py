# 210. Course Schedule II - https://leetcode.com/problems/course-schedule-ii/description/

# There are a total of numCourses courses you have to take, labeled from 0 to numCourses - 1. You are given an array prerequisites where prerequisites[i] = [ai, bi] indicates that you must take course bi first if you want to take course ai.

# For example, the pair [0, 1], indicates that to take course 0 you have to first take course 1.
# Return the ordering of courses you should take to finish all courses. If there are many valid answers, return any of them. If it is impossible to finish all courses, return an empty array.

################################### Examples ###################################

# Example 1:

# Input: numCourses = 2, prerequisites = [[1,0]]
# Output: [0,1]
# Explanation: There are a total of 2 courses to take. To take course 1 you should have finished course 0. So the correct course order is [0,1].

# Example 2:
# Input: numCourses = 4, prerequisites = [[1,0],[2,0],[3,1],[3,2]]
# Output: [0,2,1,3]
# Explanation: There are a total of 4 courses to take. To take course 3 you should have finished both courses 1 and 2. Both courses 1 and 2 should be taken after you finished course 0.
# So one correct course order is [0,1,2,3]. Another correct ordering is [0,2,1,3].

# Example 3:
# Input: numCourses = 1, prerequisites = []
# Output: [0]

################################### Solution ###################################

from collections import defaultdict

class Solution:
    def findOrder(self, numCourses: int, prerequisites: list[list[int]]) -> list[int]:
        output = []
        visit = set()
        prereq = defaultdict(list)

        for i in range(numCourses):
            prereq[i] = []
        
        for course, pre in prerequisites:
            prereq[course].append(pre)


        def dfs(course):
            if course in visit:
                return False # cycle
            if course in output:
                return True # revisiting the course because they could be pre-reqs

            visit.add(course)
            for pre in prereq[course]:
                if not dfs(pre):
                    return False
            
            visit.remove(course)
            output.append(course)
            return True

        for i in range(numCourses):
            if not dfs(i):
                return []
        return output

################################## Complexity ##################################

# Time complexity: Θ(V+E)
# Space complexity: O(V+E)