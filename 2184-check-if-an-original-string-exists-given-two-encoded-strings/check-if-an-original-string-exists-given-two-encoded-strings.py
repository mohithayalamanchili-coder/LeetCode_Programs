from functools import lru_cache
class Solution:
    def possiblyEquals(self, s1: str, s2: str) -> bool:
        @lru_cache(None)
        def dfs(i, j, diff):
            if i == len(s1) and j == len(s2):
                return diff == 0
            # Parse numbers in s1
            num = 0
            for k in range(i, min(i + 3, len(s1))):
                if s1[k].isdigit():
                    num = num * 10 + int(s1[k])
                    if dfs(k + 1, j, diff + num):
                        return True
                else:
                    break
            # Parse numbers in s2
            num = 0
            for k in range(j, min(j + 3, len(s2))):
                if s2[k].isdigit():
                    num = num * 10 + int(s2[k])
                    if dfs(i, k + 1, diff - num):
                        return True
                else:
                    break
            # Extra characters from s1
            if diff < 0 and i < len(s1) and s1[i].isalpha():
                if dfs(i + 1, j, diff + 1):
                    return True
            # Extra characters from s2
            if diff > 0 and j < len(s2) and s2[j].isalpha():
                if dfs(i, j + 1, diff - 1):
                    return True
            # Match characters
            if diff == 0 and i < len(s1) and j < len(s2):
                if s1[i].isalpha() and s2[j].isalpha():
                    if s1[i] == s2[j]:
                        return dfs(i + 1, j + 1, 0)
            return False

        return dfs(0, 0, 0)