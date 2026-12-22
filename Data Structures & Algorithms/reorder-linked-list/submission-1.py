
class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        slow, fast = head, head.next
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
        second = slow.next
        prev = slow.next = None # delinking the middle
        while second: # reversing the second half
            temp = second.next
            second.next = prev
            prev = second
            second = temp
        
        first, second = head, prev # mergin the shit
        while second:
            temp1, temp2 = first.next, second.next
            first.next = second
            second.next = temp1
            first, second = temp1, temp2