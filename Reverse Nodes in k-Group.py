class Solution:
    def reverseKGroup(self, head, k):
        dummy = ListNode(0)
        dummy.next = head
        group_previous = dummy

        while True:
            # Find the kth node from group_previous
            kth = group_previous
            for _ in range(k):
                kth = kth.next
                if not kth:
                    return dummy.next

            group_next = kth.next

            # Reverse nodes in the current group
            previous = group_next
            current = group_previous.next

            while current != group_next:
                next_node = current.next
                current.next = previous
                previous = current
                current = next_node

            # Connect reversed group to the list
            first_node = group_previous.next
            group_previous.next = kth
            group_previous = first_node
