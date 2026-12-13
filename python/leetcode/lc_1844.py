# @lc app=leetcode id=1844 lang=python3

# @lc code=start
class Solution:
    """leetcode 1844. Replace All Digits with Characters"""

    def replaceDigits(self, s: str) -> str:
        ans = list(s)
        for i in range(1, len(s), 2):
            ans[i] = chr(ord(s[i - 1]) + int(s[i]))
        return "".join(ans)


# @lc code=end


if __name__ == "__main__":
    print(Solution().replaceDigits(s="a1c1e1"))
