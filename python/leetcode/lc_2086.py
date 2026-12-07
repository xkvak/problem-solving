# @lc app=leetcode id=2086 lang=python3

# @lc code=start
class Solution:
    """leetcode 2086. Minimum Number of Food Buckets to Feed the Hamsters"""

    def minimumBuckets(self, hamsters: str) -> int:
        n = len(hamsters)
        idx = 0
        ans = 0
        while idx < n:
            if hamsters[idx] == "H":
                if idx + 1 < n and hamsters[idx + 1] == ".":
                    ans += 1
                    idx += 3
                elif idx > 0 and hamsters[idx - 1] == ".":
                    ans += 1
                    idx += 1
                else:
                    return -1
            else:
                idx += 1
        return ans


# @lc code=end


if __name__ == "__main__":
    print(Solution().minimumBuckets(hamsters="H..H"))
