class Solution:
    def maxSubarraySumCircular(self, nums: List[int]) -> int:
        cur_max = 0 
        cur_min = 0 
        max_sum = nums[0]
        min_sum = nums[0]
        total = 0 
        for x in nums: 
            cur_min = min(x, cur_min +x )
            min_sum = min(min_sum , cur_min)
            cur_max = max(x, cur_max +  x)
            max_sum = max(max_sum, cur_max)
            total+= x 
        return max_sum if max_sum < 0 else max(max_sum, total - min_sum ) 