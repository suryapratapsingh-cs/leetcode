from typing import List

class Solution:
    def maximumSaleItems(self, items: List[List[int]], budget: int) -> int:
        n = len(items)
        
        # 1. Count frequency of each factor (1 <= factor_i <= n)
        freq = [0] * (n + 1)
        for factor, _ in items:
            freq[factor] += 1
            
        # 2. Compute divisible_count[f] = total items whose factor is a multiple of f
        divisible_count = [0] * (n + 1)
        for f in range(1, n + 1):
            if freq[f] > 0:
                for multiple in range(f, n + 1, f):
                    divisible_count[f] += freq[multiple]
                    
        # 3. Sort items by price ascending
        items.sort(key=lambda x: x[1])
        min_price = items[0][1]
        
        total_items = 0
        
        # 4. Greedily buy "value-2" boosted copies while cheaper than 2 single cheapest copies
        for factor, price in items:
            if price >= 2 * min_price:
                break
                
            gain = divisible_count[factor] - 1  # Exclude item i itself
            if gain <= 0:
                continue
                
            can_buy = min(gain, budget // price)
            total_items += can_buy * 2
            budget -= can_buy * price
            
            if budget < price:
                break
                
        # 5. Spend remaining budget on single copies of the cheapest item
        total_items += budget // min_price
        
        return total_items
