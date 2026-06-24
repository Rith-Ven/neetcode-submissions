class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        #   Solution 1 - Brute force O(n^2)
        """
        for i in range(len(nums)):
            for j in range(i+1,len(nums)):
                if nums[i] == nums[j]:
                    return True
        return False
        """

        #   Solution 2 - Sorting O(nlogn)
        """
        nums.sort()
        for i in range(1,len(nums)):
            if nums[i]== nums[i-1]:
                return True
        return False
        """

        #   Solution 3 - Hash Set O(n) time and O(n) space
        #Lets us insert elements into the hash set in O(1) time each
        #Lets us check and ask if a certain value exists
        hashset = set()
        
        for n in nums:
            if n in hashset:
                return True
            hashset.add(n)
        return False



