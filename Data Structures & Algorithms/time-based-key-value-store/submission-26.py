class TimeMap:

    def __init__(self):

        self.map = defaultdict(list)
        

    def set(self, key: str, value: str, timestamp: int) -> None:
        self.map[key].append([value, timestamp])
        

    def get(self, key: str, timestamp: int) -> str:
        arr = self.map[key]
        '''
        alice : [test, 3], [test, 4], [test, 5]
        '''

        res = ""

        l, r = 0, len(arr) - 1 
        while l <= r:
            mid = (l + r) // 2
            
            if arr[mid][1] <= timestamp:
                res = arr[mid][0]
                l = mid + 1 
            
            else:
                r = mid - 1 
        
        return res
                
     
        




        
            
        
            
        



        
