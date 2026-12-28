class Solution:
    def findMaxConsecutiveOnes(self, nums: List[int]) -> int:
        c = 0
        cons = 0
        for i in nums:
            if i == 1:
                c += 1
        
            else:
                cons =  max(c,cons)
                c = 0
        cons =  max(c,cons)
        return cons

