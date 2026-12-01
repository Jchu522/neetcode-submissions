# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        # basically we want to have the link list skip one and also have every other to find the middle of the linked list
        # one be the end of the linked list going backwards
        
        fast = head
        second = head
        
        while fast and fast.next:
            fast = fast.next.next
            second = second.next
        slow = second.next
        second.next = None

        prev = None
        
        while slow:
            temp = slow.next
            slow.next = prev
            prev = slow
            slow = temp

        while head and prev :

            temp1 = head.next
            temp2 = prev.next

            head.next = prev
            prev.next = temp1

            head = temp1
            prev = temp2




            
