class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq = {}
        arr = []
        for i in nums: 
            freq[i] = freq.get(i, 0) + 1 
        for u, v in freq.items(): 
            arr.append((u,  v))
        arr2 = sorted(arr, key = lambda x: x[1], reverse = True ) 
        result  = []
        for i in arr2[:k]:  
            result.append(i[0])      
        return result 