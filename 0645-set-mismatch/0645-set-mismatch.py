class Solution(object):
    def findErrorNums(self, nums):
        frequency = {}
        for num in nums :
           frequency[num] = frequency.get(num,0)+1
        duplicate = 0 
        missing = 0 
        for i in range (0 , len(nums)+1):
            count = frequency.get(i,0)
            if count == 2:
                duplicate = i
            elif count == 0:
                missing = i 
        return [duplicate,missing] 

    
