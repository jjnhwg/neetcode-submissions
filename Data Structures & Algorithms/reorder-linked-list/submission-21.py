# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:

        #find mid 

        slow, fast = head, head
        while fast and fast.next:
            slow = slow.next 
            fast = fast.next.next

        second = slow.next 
        slow.next = None
        
        #slow is now equal to the start of the second half 
        new_head = None
        while second:
            temp = second.next 
            second.next = new_head
            new_head = second
            second = temp 
        
        #new_head now head of reversed linked list 

        dummy = new = ListNode()

        while head or new_head:
            if head:
                new.next = head
                head = head.next

                new = new.next
            if new_head:
                new.next = new_head
                new_head = new_head.next
            
                new = new.next

            

        return head




        