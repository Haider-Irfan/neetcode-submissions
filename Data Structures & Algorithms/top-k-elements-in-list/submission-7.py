class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:

        my_dict = {}

        for i in nums:
            if i not in my_dict:
                my_dict[i] = 1
            else:
                my_dict[i] += 1
        
        sorted_items = sorted(my_dict, key=my_dict.get, reverse=True)

# 3. Slice the list to keep only the top K items
        top_k_items = sorted_items[:k]

        return top_k_items

         
