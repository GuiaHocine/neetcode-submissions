# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        # basically is like this in modern syntax: 
        # def reverseList(self, head: ListNode | None) -> ListNode | None:
           
        # using while loop:

           if not head:
                return head

           previous_head = None
           while head is not None:
                next_head = head.next 
                head.next = previous_head
                previous_head = head
                head = next_head
        
           return previous_head

      

        # recursion is just wild
        