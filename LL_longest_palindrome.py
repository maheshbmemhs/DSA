class Node:

    def __init__(self, val):
        self.val = val
        self.next = None


head = None


def insert_node(position, value):
    # @param position, an integer
    # @param value, an integer
    global head
    curr = Node(value)
    if position == 1:
        curr.next = head
        head = curr
        return

    if position > 2 and head.next == None:  ## its for if they ask to insert position which is not there when only 1 node is present
        return

    temp = head
    cnt = 1

    while cnt < position - 1:
        if temp == None:
            return

        temp = temp.next
        cnt += 1

    curr.next = temp.next
    temp.next = curr


def delete_node(position):
    # @param position, integer
    # @return an integer
    global head
    if head == None:
        return
    if position == 1:
        head = head.next
        return

    if position > 2 and head.next == None:
        return

    prev = None
    temp = head
    cnt = 1

    while cnt < position and temp is not None:
        prev = temp
        temp = temp.next

        cnt += 1

    if temp == None:
        return

    prev.next = temp.next


def print_ll():
    # Output each element followed by a space
    global head
    temp = head
    ans = []
    while temp != None:
        ans.append(str(temp.val))
        temp = temp.next

    print(" ".join(ans))

A1 = [2,1,2,1,2,2,1,3,2,2]

for i,x in enumerate(A1):
    insert_node(i+1, x)

print_ll()


def solve(A):
    head = A
    prev = None
    curr = head
    ans = float('-inf')
    pp = 0
    while curr != None:
        pp+=1
        temp = curr.next
        curr.next = prev

        ## odd
        h1 = curr.next
        h2 = temp
        flag = 1
        cnt = 0
        # if h1==None or h2==None:
        #     flag=0
        while h1 != None and h2 != None:
            if h1.val != h2.val:
                flag = 0
                break
            cnt += 1
            h1 = h1.next
            h2 = h2.next

        ans = max([ans, 2 * cnt + 1])

        # even
        h1 = curr
        h2 = temp
        flag = 1
        cnt = 0
        # if h1==None or h2==None:
        #     flag=0
        while h1 != None and h2 != None:
            if h1.val != h2.val:
                flag = 0
                break
            cnt += 1
            h1 = h1.next
            h2 = h2.next

        ans = max([ans, 2 * cnt])

        prev = curr
        curr = temp

    return ans

print(solve(head))