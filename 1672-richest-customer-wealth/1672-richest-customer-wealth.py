class Solution:
    def maximumWealth(self, accounts: list[list[int]]) -> int:
        max_wealth = 0
        for row in accounts:
            wealth = 0
            for amount in row:      
                wealth += amount
            max_wealth = max(max_wealth, wealth)
        return max_wealth