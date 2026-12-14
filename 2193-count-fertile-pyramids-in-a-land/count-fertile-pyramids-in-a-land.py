class Solution:
    def countPyramids(self, grid: list[list[int]]) -> int:
        m = len(grid)
        n = len(grid[0])
        def count(order):
            ans = 0
            next_dp = [0] * n
            for i in order:
                curr = [0] * n
                for j in range(n):
                    if grid[i][j] == 1:
                        left = next_dp[j - 1] if j > 0 else 0
                        middle = next_dp[j]
                        right = next_dp[j + 1] if j < n - 1 else 0
                        curr[j] = 1 + min(left, middle, right)
                        ans += curr[j] - 1
                next_dp = curr
            return ans

        normal = count(range(m - 1, -1, -1))
        inverse = count(range(m))

        return normal + inverse
