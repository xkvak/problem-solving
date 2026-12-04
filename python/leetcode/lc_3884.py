# @lc app=leetcode id=3884 lang=python3

# @lc code=start
class Solution:
    """leetcode 3884. First Matching Character From Both Ends"""

    def firstMatchingIndex(self, s: str) -> int:
        left, right = 0, len(s) - 1
        while left <= right:
            if s[left] == s[right]:
                return left
            left += 1
            right -= 1

        return -1


# @lc code=end


if __name__ == "__main__":
    print(Solution().firstMatchingIndex(s="abc"))
