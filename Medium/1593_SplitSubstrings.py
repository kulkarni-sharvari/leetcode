# 1593. Split a String Into the Max Number of Unique Substrings - https://leetcode.com/problems/split-a-string-into-the-max-number-of-unique-substrings/description/

# Given a string s, return the maximum number of unique substrings that the given string can be split into.

# You can split string s into any list of non-empty substrings, where the concatenation of the substrings forms the original string. However, you must split the substrings such that all of them are unique.

# A substring is a contiguous sequence of characters within a string.

################################### Examples ###################################

# Example 1:
# Input: s = "ababccc"
# Output: 5
# Explanation: One way to split maximally is ['a', 'b', 'ab', 'c', 'cc']. Splitting like ['a', 'b', 'a', 'b', 'c', 'cc'] is not valid as you have 'a' and 'b' multiple times.

# Example 2:
# Input: s = "aba"
# Output: 2
# Explanation: One way to split maximally is ['a', 'ba'].

# Example 3:
# Input: s = "aa"
# Output: 1
# Explanation: It is impossible to split the string any further.

################################### Solution ###################################

class Solution:
    def maxUniqueSplit(self, s: str) -> int:
        n = len(s)
        curr = set()

        def backtracking(i):
            if i>=n:
                return 0
            res=0
            for j in range(i,n):
                substr = s[i:j+1]
                if substr not in curr:
                    curr.add(substr)
                    res = max(1+backtracking(j+1), res)
                    curr.remove(substr)
            return res  

        return backtracking(0)