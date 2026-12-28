class Solution:
    def replaceElements(self, arr: List[int]) -> List[int]:
        length = len(arr)
        maxRight  = -1
        for i in range(length - 1,-1,-1):
            temp_current = arr[i]
            arr[i] = maxRight
            if temp_current > maxRight:
                maxRight = temp_current
        return arr
