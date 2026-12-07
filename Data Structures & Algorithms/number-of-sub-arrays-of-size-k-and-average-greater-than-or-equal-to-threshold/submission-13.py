from collections import deque
class Solution:
    def numOfSubarrays(self, arr: List[int], k: int, threshold: int) -> int:
        window = 0
        count = 0
        L= 0 
        for R in range(len(arr)): 
            window += arr[R]
            if R - L +  1 > k : 
                window -= arr[L]
                L+= 1 
            if R- L + 1 == k : 
                print(window )
                if window >= threshold * k : 
                    count +=  1
             
        return count 
