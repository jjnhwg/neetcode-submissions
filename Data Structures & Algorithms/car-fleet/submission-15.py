class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        '''
        given two parallel arrays one array consists of a cars speed
        and other array consist of the cars position

        target - posiition / speed is when a car will reach the target 

        time = 10 - 1 / 3 = 3

        time = 10 - 4 / 2 = 3 

        same car fleet

        '''

        pairs = []

        for p, s in zip(position, speed):
            pairs.append([p, s])

        pairs.sort(reverse=True)
        stack = []

        for pos, speed in pairs:
            time = (target - pos) / speed 
            if not stack or stack[-1] < time:
                stack.append(time)
            
        
        return len(stack)

            



        
        






        