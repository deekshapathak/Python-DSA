# Question - find the cycle starting point


class ListNode:
    def __init__(self,val=0):
        self.val=val
        self.next=None



class Soluation:
    def detectCyle(self,head):
        slow = head
        fast = head

        while fast is not None and fast.next is not None:

            slow = slow.next
            fast=fast.next.next

            if slow ==fast:
                slow = head

                while slow!=fast:
                    slow = slow.next
                    fast=fast.next
                return slow
        return None



# create the ll


head = ListNode(5)
head.next = ListNode(9)
head.next.next = ListNode(1)
head.next.next.next = ListNode(7)
head.next.next.next.next = ListNode(6)
head.next.next.next.next.next = ListNode(1)
head.next.next.next.next.next.next = ListNode(9)
head.next.next.next.next.next.next.next = ListNode(2)
head.next.next.next.next.next.next.next.next = ListNode(8)

# crete cycle -
head.next.next.next.next.next.next.next.next.next = head.next.next

obj = Soluation()
result = obj.detectCyle(head)

# print the output
if result:
    print("cycle start at",result.val)
else:
    print("no cycle formed")
