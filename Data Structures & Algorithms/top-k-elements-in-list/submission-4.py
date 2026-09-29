class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:

        my_dict = {}

        for i in nums:
            if i not in my_dict:
                my_dict[i] = 1
            else:
                my_dict[i] += 1
        
        top_k_keys = heapq.nlargest(k, my_dict, key=my_dict.get)

        return top_k_keys

         
