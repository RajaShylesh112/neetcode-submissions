class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        prod = []
        prodrev = [] 
        k = 1
        for i in nums: 
            k *= i 
            prod.append(k)
        k =1 
        for i in nums[::-1]: 
            k *= i 
            prodrev.append(k)
        prodrev = prodrev[::-1]
        result = [1 for _ in range(len(nums))]
        for i in range(len(nums)): 
            a = prod[i-1] if i-1 >=0 else 1 
            b = prodrev[i+1] if i+ 1 < len(nums) else 1 
            result[i] = a * b
        return result  