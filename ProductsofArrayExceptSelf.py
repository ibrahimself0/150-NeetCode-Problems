from collections import Counter


class Solution:
    def productExceptSelf(self, nums: list[int]) -> list[int]:
        products = []
        x = 1
        counter = Counter(nums)

        if counter[0] == 1:
            for i in nums:
                if i == 0:
                    continue
                x *= i
        else:
            for i in nums:
                x *= i

        for num in nums:
            if counter[0] == 1:
                products.append(x if num == 0 else 0)
            elif counter[0] > 1:
                products.append(0)
            else:
                products.append(x // num)

        return products
