# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution: 
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        
        if (not list1) and (not list2):
            return None
        
        if (list1) and (not list2):
            return list1
        
        if (list2) and (not list1):
            return list2

        
        head_start = None
        if list1.val <= list2.val:
            head_start = list1
            list1 = list1.next
        else:
            head_start = list2
            list2 = list2.next
        
        head_start.next = self.mergeTwoLists(list1,list2)

        return head_start