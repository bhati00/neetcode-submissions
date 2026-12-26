class Solution:
    def reverseKGroup(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:

        if not head or k == 1:
            return head

        # Calculate number of complete groups
        temp = head
        length = 0

        while temp:
            length += 1
            temp = temp.next

        times = length // k

        newhead = head
        prev_group_end = None
        temp = head

        while times > 0:

            group_start = temp
            group_next = temp

            # Find the node after this group
            for _ in range(k):
                group_next = group_next.next

            # Reverse current group
            prev = None
            curr = temp

            for _ in range(k):
                nxt = curr.next
                curr.next = prev
                prev = curr
                curr = nxt

            # Connect previous group to current reversed group
            if prev_group_end:
                prev_group_end.next = prev
            else:
                newhead = prev

            # Connect current group to the next group
            group_start.next = group_next

            # Old group start is now the group end
            prev_group_end = group_start

            temp = group_next
            times -= 1

        return newhead