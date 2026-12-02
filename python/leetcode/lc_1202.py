# @lc app=leetcode id=1202 lang=python3

# @lc code=start
from collections import defaultdict, deque


class Solution:
    """leetcode 1202. Smallest String With Swaps"""

    def smallestStringWithSwaps(self, s: str, pairs: list[list[int]]) -> str:
        n = len(s)
        adj = defaultdict(list)
        for x, y in pairs:
            adj[x].append(y)
            adj[y].append(x)

        seen, ans = set(), list(s)
        for i in range(n):
            if i in seen:
                continue
            seen.add(i)
            group = [i]
            q = deque([i])
            while q:
                curr = q.pop()
                for nxt in adj[curr]:
                    if nxt in seen:
                        continue
                    seen.add(nxt)
                    q.append(nxt)
                    group.append(nxt)

            group.sort()
            chars = sorted(s[j] for j in group)
            for i, j in zip(group, chars, strict=True):
                ans[i] = j

        return "".join(ans)


# @lc code=end


if __name__ == "__main__":
    print(Solution().smallestStringWithSwaps(s="dcab", pairs=[[0, 3], [1, 2], [0, 2]]))
