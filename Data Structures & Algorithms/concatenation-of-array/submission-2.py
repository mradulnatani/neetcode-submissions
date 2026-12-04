class Solution:
    def getConcatenation(self, nums: List[int]) -> List[int]:
        list_len = [None] * (2*len(nums))
        list_len = nums + nums
        return list_len
        
        