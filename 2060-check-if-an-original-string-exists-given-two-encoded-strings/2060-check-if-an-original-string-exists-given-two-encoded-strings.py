from functools import lru_cache

class Solution:
    def possiblyEquals(self, s1: str, s2: str) -> bool:

        n, m = len(s1), len(s2)

        @lru_cache(None)
        def dfs(i, j, diff):

            if i == n and j == m:
                return diff == 0

            # Read numbers from s1
            if i < n and s1[i].isdigit():
                num = 0

                while i < n and s1[i].isdigit():
                    num = num * 10 + int(s1[i])
                    if dfs(i + 1, j, diff + num):
                        return True
                    i += 1

                return False

            # Read numbers from s2
            if j < m and s2[j].isdigit():
                num = 0

                while j < m and s2[j].isdigit():
                    num = num * 10 + int(s2[j])
                    if dfs(i, j + 1, diff - num):
                        return True
                    j += 1

                return False

            # s1 has extra unmatched characters
            if diff > 0:
                return j < m and dfs(i, j + 1, diff - 1)

            # s2 has extra unmatched characters
            if diff < 0:
                return i < n and dfs(i + 1, j, diff + 1)

            # Both characters must match
            return (
                i < n and j < m
                and s1[i] == s2[j]
                and dfs(i + 1, j + 1, 0)
            )

        return dfs(0, 0, 0)