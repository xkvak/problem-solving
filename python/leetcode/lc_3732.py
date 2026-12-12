# @lc app=leetcode id=3732 lang=python3

# @lc code=start
from heapq import nlargest


class Solution:
    """leetcode 3732. Maximum Product of Three Elements After One Replacement"""

    def maxProduct(self, nums: list[int]) -> int:
        large = nlargest(2, map(abs, nums))
        return abs(large[0] * large[1] * 10**5)


# @lc code=end


if __name__ == "__main__":
    print(Solution().maxProduct(nums=[-4, -2, -1, -3]))
