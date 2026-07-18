class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        # Brute Force - Time complexity O(n^2), space complexity of O(1)
        # for i in range(len(nums)):
        #     for j in range(i+1, len(nums)):
        #         if nums[i] + nums[j] == target:
        #             return [i,j]
        # return []
        #--------------------
        
        #Sorting - Time complexity O(nlogn), space complexity of O(n)
        # A=[]
        # for i, num in enumerate(nums): # Enumerate iterates through while tracking index number and the element
        #     A.append([num,i]) #Create copy of array and sort in ascending order

        # A.sort() #Sorts in ascending order
        # i,j = 0, len(nums) - 1 #Create two pointers, 1 @ beginning and 1 @ end
        # while i < j:
        #     cur = A[i][0] + A[j][0] #Check if sum equals target
        #     if cur == target:
        #         return [min(A[i][1], A[j][1]), max(A[i][1], A[j][1])]
        #     elif cur < target:
        #         i+=1 #Move up from the left 
        #     else:
        #         j+=1 #Move down from the right 
        # return []
        #--------------------
       
        # #Hash map (Two pass) - Time complexity = O(n) = space complexity
        # indices = {} # Store val and index of each elem 
        # for i,n in enumerate(nums):
        #     indices[n] = i

        # for i, n in enumerate(nums):
        #     diff = target - n
        #     if diff in indices and indices[diff] != i:
        #         return [i, indices[diff]]
        # return []

        #Hash map (one pass) - same time and space complexity as above
        #MOST OPTIMAL
        previousMap = {}

        for i, n in enumerate(nums):
            diff = target - n
            if diff in previousMap:
                return [previousMap[diff],i]
            previousMap[n] = i





