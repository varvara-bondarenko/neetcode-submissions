class Solution:
    def missingNumber(self, nums: list[int]) -> int:
        n = len(nums)
        ideal_set = set()       # length = n 
        
        for i in range(0, n + 1):
            ideal_set.add(i)
            
        nums_set = set(nums)
        
        return (ideal_set - nums_set).pop()