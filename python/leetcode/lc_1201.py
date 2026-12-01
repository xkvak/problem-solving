# @lc app=leetcode id=1201 lang=python3

# @lc code=start


from math import lcm


class Solution:
    """leetcode 1201. Ugly Number III"""

    def nthUglyNumber(self, n: int, a: int, b: int, c: int) -> int:
        lo, hi = 0, 2 * 10**9
        while lo < hi:
            mid = (lo + hi) // 2
            cnt = (
                mid // a
                + mid // b
                + mid // c
                - mid // lcm(a, b)
                - mid // lcm(a, c)
                - mid // lcm(b, c)
                + mid // lcm(a, b, c)
            )

            if cnt < n:
                lo = mid + 1
            else:
                hi = mid

        return lo


# @lc code=end


if __name__ == "__main__":
    print(Solution().nthUglyNumber(n=5, a=2, b=11, c=13))
