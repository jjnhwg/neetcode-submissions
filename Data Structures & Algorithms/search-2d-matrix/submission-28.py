class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        '''


        '''



        l, r = 0, len(matrix) - 1 

        while l <= r: 
            mid = (r + l) // 2
            
            if target <= matrix[mid][-1] and target >= matrix[mid][0]:
                break

            if target > matrix[mid][-1]:
                l = mid + 1 
            
            elif target < matrix[mid][0]:
                r = mid - 1
            
        arr = matrix[mid]

        l, r = 0, len(arr) - 1

        while l <= r:
            mid = (r + l) // 2

            if target > arr[mid]:
                l = mid + 1 
            elif target < arr[mid]:
                r = mid - 1
            else:
                return True
        
        return False
            

              
        