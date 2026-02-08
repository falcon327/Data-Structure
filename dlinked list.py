class dnode:
    def __init__(self, x):
        self.data = x
        self.next = None
        self.back = None

class dlinkedlist:
    def __init__(self):
        self.head = None

    def display(self):
        c = self.head
        elements = []
        while c:
            elements.append(str(c.data))
            c = c.next
        print(" <-> ".join(elements) if elements else "List is empty")

    def delete_first(self):
        if self.head is None:
            print('error 0: List is empty')
            return
        if self.head.next is None:
            self.head = None
        else:
            self.head = self.head.next
            self.head.back = None

    def delete_last(self):
        if self.head is None:
            print('error 0')
            return
        if self.head.next is None:
            self.delete_first()
            return
        c = self.head
        while c.next:
            c = c.next
        c.back.next = None

    def delete_after(self, x):
        if self.head is None:
            print('error 0')
            return
        c = self.head
        while c:
            if c.data == x:
                if c.next:
                    target = c.next
                    c.next = target.next
                    if target.next:
                        target.next.back = c
                    return
                print('x is last, nothing to delete after')
                return
            c = c.next
        print('not found')

    def delete_before(self, x):
        if self.head is None:
            print('error 0')
            return
        if self.head.data == x:
            print('error: nothing before head')
            return
        c = self.head
        while c:
            if c.data == x:
                target = c.back
                if target == self.head:
                    self.delete_first()
                else:
                    target.back.next = c
                    c.back = target.back
                return
            c = c.next
        print('not found')

    def delete_x(self, x):
        if self.head is None:
            print('error 0')
            return
        c = self.head
        while c:
            if c.data == x:
                if c == self.head:
                    self.delete_first()
                elif c.next is None:
                    self.delete_last()
                else:
                    c.back.next = c.next
                    c.next.back = c.back
                return
            c = c.next
        print('not found')

    def insert_first(self, x):
        new_node = dnode(x)
        if self.head is None:
            self.head = new_node
            return
        new_node.next = self.head
        self.head.back = new_node
        self.head = new_node

    def insert_last(self, x):
        if self.head is None:
            self.insert_first(x)
            return
        c = self.head
        while c.next:
            c = c.next
        new_node = dnode(x)
        c.next = new_node
        new_node.back = c

    def insert_after(self, x, y):
        c = self.head
        while c:
            if c.data == x:
                if c.next is None:
                    self.insert_last(y)
                else:
                    new_node = dnode(y)
                    new_node.next = c.next
                    new_node.back = c
                    c.next.back = new_node
                    c.next = new_node
                return
            c = c.next
        print(f'data {x} not found')

    def insert_before(self, x, y):
        c = self.head
        while c:
            if c.data == x:
                if c == self.head:
                    self.insert_first(y)
                else:
                    new_node = dnode(y)
                    new_node.back = c.back
                    new_node.next = c
                    c.back.next = new_node
                    c.back = new_node
                return
            c = c.next
        print(f'data {x} not found')

    def search(self, x):
        c = self.head
        index = 0
        while c:
            if c.data == x:
                return f"Found {x} at index {index}"
            c = c.next
            index += 1
        return "Not Found"

    def reverse_list(self):
        curr = self.head
        if curr is None:
            return
        while curr:
            temp = curr.next
            curr.next = curr.back
            curr.back = temp
            if temp is None:
                self.head = curr
            curr = temp


dll = dlinkedlist()
dll.insert_first(10)
dll.insert_last(20)
dll.insert_after(10, 15)
print("List after inserts:")
dll.display()  # 10 <-> 15 <-> 20

print("\nSearching for 15:")
print(dll.search(15))

print("\nReversing the list:")
dll.reverse_list()
dll.display()  # 20 <-> 15 <-> 10

print("\nDeleting 15:")
dll.delete_x(15)
dll.display()  # 20 <-> 100
