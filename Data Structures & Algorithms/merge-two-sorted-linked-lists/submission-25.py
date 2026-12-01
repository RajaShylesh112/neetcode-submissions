# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        Flist = ListNode(None)
        temp = Flist  
        cur1 = list1 
        cur2 = list2 
        while(cur1 and cur2): 
            if cur1.val >= cur2.val: 
                temp.next = cur2  
                cur2 = cur2.next
            else: 
                temp.next = cur1 
                cur1 = cur1.next
            temp = temp.next 
        while(cur1): 
            temp.next = cur1 
            cur1 = cur1.next 
            temp =temp.next 
        while(cur2): 
            temp.next = cur2 
            cur2 = cur2.next
            temp = temp.next 
        return Flist.next 
