# Definition for a pair.
# class Pair:
#     def __init__(self, key: int, value: str):
#         self.key = key
#         self.value = value
class Solution:
    def insertionSort(self, pairs: List[Pair]) -> List[List[Pair]]:
        if not pairs:
            return []

        results = [[]]
        results.append(pairs.copy())
        for i in range(1, len(pairs)):
            j = i - 1
            if pairs[i].key < pairs[j].key:
                pairs[i], pairs[j] = pairs[j], pairs[i]
                while j != 0:
                    j -= 1
                    if pairs[j+1].key < pairs[j].key:
                        pairs[j+1], pairs[j] = pairs[j], pairs[j+1]
            results.append(pairs.copy())
        
        results.pop(0)
                
        return results
