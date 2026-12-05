# @lc app=leetcode id=3561 lang=python3

# @lc code=start


class Solution:
    """leetcode 3561. Resulting String After Adjacent Removals"""

    def resultingString(self, s: str) -> str:
        stack = []
        for curr in s:
            if stack and abs(ord(stack[-1]) - ord(curr)) in (1, 25):
                stack.pop()
            else:
                stack.append(curr)

        return "".join(list(stack))


# @lc code=end


if __name__ == "__main__":
    print(Solution().resultingString(s="zadb"))
