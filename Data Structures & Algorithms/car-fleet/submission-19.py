class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        '''
        target - position / speed = when the cars get there and
        '''


        values = []

        for pos, fast in zip(position, speed):
            values.append([pos, fast])
        stack = []

        values.sort()

        for i in range(len(values) - 1, -1, -1):
            element = values[i]

            rate = (target - element[0]) / element[1]

            if not stack or stack[-1] < rate:
                stack.append(rate)
            
        return len(stack)


        