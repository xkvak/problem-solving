# @lc app=leetcode id=2295 lang=python3

# @lc code=start
class Solution:
    """leetcode 2295. Replace Elements in an Array"""

    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        origin = {}
        for old, new in operations:
            origin[new] = origin.pop(old, old)
        final = {orig: cur for cur, orig in origin.items()}
        return [final.get(num, num) for num in nums]


# @lc code=end


if __name__ == "__main__":
    print(Solution().arrayChange(nums=[1,2,4,6], operations=[[1,3],[4,7],[6,1]]))
