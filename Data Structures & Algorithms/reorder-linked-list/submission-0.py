class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        if not head or not head.next:
            return

        slow, fast = head, head
        prev = None
        while fast and fast.next:
            prev = slow
            slow = slow.next
            fast = fast.next.next
        if fast: # odd length
            prev = slow

        temp = []
        while slow:
            print(slow.val)
            temp.append(slow)
            slow = slow.next
        prev.next = None

        curr = head
        while temp :
            nxt = curr.next
            node = temp.pop()
            curr.next = node
            node.next = nxt
            curr = nxt
