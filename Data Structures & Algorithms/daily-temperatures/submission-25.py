class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:


        '''
        input is an array of temperatures where output is ana rray of temepratres where it represnets
        how many days after there was warmer temp 
        '''
    

        stack = []


        res = [0] * len(temperatures)


        for i in range(len(temperatures)):

            while stack and stack[-1][0] < temperatures[i]:
                value = stack.pop()
                res[value[1]] = i - value[1] 



            stack.append([temperatures[i], i])
        
        return res



        