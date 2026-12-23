class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        # Goal : O(1) space and O(n) time complexity
        # brute force: O(n²) : nested loop

        buy_price = 0
        profit = 0
        for i,p in enumerate(prices):
            if i == 0:
                buy_price = p
            else:
                diff = p - buy_price
                if diff >= 0:
                  profit = max(diff,profit)
                else:
                    buy_price = p

        return profit