# @lc app=leetcode id=1992 lang=python3

# @lc code=start


class Solution:
    """leetcode 1992. Find All Groups of Farmland"""

    def findFarmland(self, land: list[list[int]]) -> list[list[int]]:
        m, n = len(land), len(land[0])
        ans = []
        for i in range(m):
            for j in range(n):
                if land[i][j] == 0:
                    continue
                if i > 0 and land[i - 1][j] == 1:
                    continue
                if j > 0 and land[i][j - 1] == 1:
                    continue

                r, c = i, j
                while r + 1 < m and land[r + 1][j] == 1:
                    r += 1
                while c + 1 < n and land[i][c + 1] == 1:
                    c += 1
                ans.append([i, j, r, c])
        return ans

    # def findFarmland(self, land: list[list[int]]) -> list[list[int]]:
    #     def dfs(y, x):
    #         max_y, max_x, min_y, min_x = y, x, y, x
    #         for dy, dx in d:
    #             my, mx = y + dy, x + dx
    #             if m <= my or n <= mx or my < 0 or mx < 0:
    #                 continue
    #             if not land[my][mx]:
    #                 continue
    #             if visited[my][mx]:
    #                 continue

    #             visited[my][mx] = True
    #             res = dfs(my, mx)
    #             min_y = min(res[0], min_y)
    #             min_x = min(res[1], min_x)
    #             max_y = max(res[2], max_y)
    #             max_x = max(res[3], max_x)

    #         return [
    #             min_y,
    #             min_x,
    #             max_y,
    #             max_x,
    #         ]

    #     m, n = len(land), len(land[0])
    #     d = [(1, 0), (0, 1), (-1, 0), (-1, -1)]
    #     visited = [[False] * n for _ in range(m)]
    #     ans = []
    #     for i in range(m):
    #         for j in range(n):
    #             if not visited[i][j] and land[i][j]:
    #                 visited[i][j] = True
    #                 ans.append(dfs(i, j))

    #     return sorted(ans)


# @lc code=end


if __name__ == "__main__":
    print(Solution().findFarmland(land=[[1, 0, 0], [0, 1, 1], [0, 1, 1]]))
