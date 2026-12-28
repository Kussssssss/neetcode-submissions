class Solution:
    def replaceElements(self, arr: List[int]) -> List[int]:
        pivot, arr[len(arr)-1]  = arr[len(arr)-1], -1

        for i in range(len(arr)-1, 0, -1):
            if pivot >= arr[i-1]:
                arr[i-1] = pivot
            else:
                arr[i-1], pivot = pivot, arr[i-1]
            
        return arr
