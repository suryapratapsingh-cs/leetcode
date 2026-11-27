
from typing import List

class Solution:
    def maximumSaleItems(self, items: List[List[int]], budget: int) -> int:
        max_factor = max(f for f, _ in items)
        
        # Count occurrences of each factor
        freq = [0] * (max_factor + 1)
        for f, _ in items:
            freq[f] += 1
            
        # Precompute total items divisible by each factor f
        divisible_count = [0] * (max_factor + 1)
        for f in range(1, max_factor + 1):
            if freq[f] > 0:
                for multiple in range(f, max_factor + 1, f):
                    divisible_count[f] += freq[multiple]
                    
        # dp[b] = max items obtainable with exact or at most budget b
        dp = [0] * (budget + 1)
        
        # Step 1: 0/1 Knapsack for buying the FIRST copy of each item
        for f, price in items:
            if price <= budget:
                # 1 purchased copy + (divisible_count[f] - 1) free copies
                first_buy_value = divisible_count[f]
                for b in range(budget, price - 1, -1):
                    if dp[b - price] + first_buy_value > dp[b]:
                        dp[b] = dp[b - price] + first_buy_value
                        
        # Step 2: Unbounded Knapsack for ADDITIONAL copies (each gives +1 item)
        for _, price in items:
            if price <= budget:
                for b in range(price, budget + 1):
                    if dp[b - price] + 1 > dp[b]:
                        dp[b] = dp[b - price] + 1
                        
        return max(dp)
