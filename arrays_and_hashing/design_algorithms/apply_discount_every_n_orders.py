"""
Link: https://leetcode.com/problems/apply-discount-every-n-orders/

Time Complexity:
- __init__: O(P) — builds the product-to-price hash map for P products.
- getBill: O(K) — scans K purchased items in the customer's cart, doing O(1) hash map lookups for each.

Space Complexity: O(P)
- Stores P product-price pairs in product_price_map.

Concept:
- Store product prices in a hash map for O(1) lookup and use a counter to apply the discount on every nth customer.
- Why it works:
  - Fast price lookup: Mapping product_id -> price once in __init__ avoids searching the products array on every bill.
  - Periodic discount tracking: Incrementing customer_count on each getBill call and resetting it to 0 when it hits n cleanly applies the discount to every nth order without overflow.
"""

class Cashier:

    def __init__(self, n: int, discount: int, products: list[int], prices: list[int]):
        self.n = n
        self.discount = discount

        self.product_price_map = {pid:cost for pid,cost in zip(products,prices)}
        self.customer_count = 0
        

    def getBill(self, product: list[int], amount: list[int]) -> float:
        
        self.customer_count += 1
        bill = 0

        for pid,freq in zip(product,amount):
            bill += self.product_price_map[pid]*freq

        if self.customer_count == self.n:
            bill = bill* ((100-self.discount)/100)
            self.customer_count = 0

        return bill   
        


# Your Cashier object will be instantiated and called as such:
# obj = Cashier(n, discount, products, prices)
# param_1 = obj.getBill(product,amount)