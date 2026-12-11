class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        n = len(s)
        m = len(t)
        left = [-1] * (n + 1)
        right = [m] * (n + 1)
        j = 0
        for i in range(n):
            while j < m and t[j] != s[i]:
                j += 1
            if j < m:
                left[i + 1] = j
                j += 1
            else:
                left[i + 1] = m
        j = m - 1
        for i in range(n - 1, -1, -1):
            while j >= 0 and t[j] != s[i]:
                j -= 1
            if j >= 0:
                right[i] = j
                j -= 1
            else:
                right[i] = -1
        for i in range(n):
            prefix_ok = (i == 0 or left[i] != m)
            suffix_ok = (i == n - 1 or right[i + 1] >= 0)
            if prefix_ok and suffix_ok:
                if left[i] + 1 < right[i + 1]:
                    return True
        # Check without replacement
        if left[n] != m:
            return True
        return False
