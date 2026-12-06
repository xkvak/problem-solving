# @lc app=leetcode id=2097 lang=python3

# @lc code=start
from collections import defaultdict


class Solution:
    """leetcode 2097. Valid Arrangement of Pairs"""

    def validArrangement(self, pairs: list[list[int]]) -> list[list[int]]:
        adj = defaultdict(list)
        degree = defaultdict(int)
        for start, end in pairs:
            adj[start].append(end)
            degree[start] += 1
            degree[end] -= 1

        start = next((node for node in degree if degree[node] == 1), pairs[0][0])
        path, stack = [], [start]
        while stack:
            curr = stack[-1]
            if adj[curr]:
                stack.append(adj[curr].pop())
            else:
                path.append(stack.pop())

        path.reverse()
        return [[path[i], path[i + 1]] for i in range(len(path) - 1)]


# @lc code=end


if __name__ == "__main__":
    print(Solution().validArrangement(pairs=[[5, 1], [4, 5], [11, 9], [9, 4]]))
