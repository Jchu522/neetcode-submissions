class Solution:
    def reverseBetween(self, head: Optional[ListNode], left: int, right: int) -> Optional[ListNode]:
        dummy = ListNode(0, head)
        before = dummy
        for _ in range(left - 1):
            before = before.next          # node just before the segment

        curr = before.next                # first node of segment (becomes its tail)
        prev = None
        for _ in range(right - left + 1):
            nxt = curr.next
            curr.next = prev
            prev = curr
            curr = nxt

        # prev = old right node (new segment head), curr = node after the segment
        before.next.next = curr           # old left node -> rest of list
        before.next = prev                # prefix -> reversed segment
        return dummy.next