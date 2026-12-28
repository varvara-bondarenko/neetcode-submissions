class Solution:
    def findMaxLength(self, nums: List[int]) -> int:
        counter_dict = {}
        out = 0
        
        for i in range(len(nums)):
            run_counter = [0] * (len(nums))
            counter_dict[0] = 0
            counter_dict[1] = 0

            for j, num in enumerate(nums[i-1:]): 
                if num == 0: 
                    run_counter[j] = run_counter[j-1] - 1 
                    counter_dict[0] += 1
                elif num == 1: 
                    run_counter[j] = run_counter[j-1] + 1
                    counter_dict[1] += 1
                
                if run_counter[j] == 0 and counter_dict[0] > out:
                    out = counter_dict[0] 

        return out * 2
            