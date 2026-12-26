class Solution:
    def minPathSum(self, grid: list[list[int]]) -> int:
        rows, cols = len(grid), len(grid[0])
        dp = [0] * cols
        
        # Initialize the first row
        dp[0] = grid[0][0]
        for c in range(1, cols):
            dp[c] = dp[c - 1] + grid[0][c]
            
        # Fill out the rest of the grid row by row
        for r in range(1, rows):
            dp[0] += grid[r][0]  # First column can only be reached from above
            for c in range(1, cols):
                dp[c] = grid[r][c] + min(dp[c], dp[c - 1])
                
        return dp[-1]
