# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    #pl why does doing one more make it acc be the mid point
    def reorderList(self, head: Optional[ListNode]) -> None:


        #find the mid point where we reverse 
        slow, fast = head, head.next
    
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next

        #slow is the midpoint 
        mid = slow.next
        slow.next = None 
        prev = None 
        #reverse the second half of the array 
        while mid:
            temp = mid.next
            mid.next = prev 
            prev = mid
            mid = temp


        #create original array 
        while prev:
            temp = head.next
            temp1 = prev.next
            
            head.next = prev
            prev.next = temp

            head = temp 
            prev = temp1



             


        