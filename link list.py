class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

class LinkedList:
    def __init__(self):
        self.head = None

    def insert(self, x):
        # این متد همان insert_last است
        self.insert_last(x)

    def insert_first(self, x):
        a = Node(x)
        a.next = self.head
        self.head = a

    def insert_last(self, x):
        if self.head is None:
            self.head = Node(x)
        else:
            a = Node(x)
            c = self.head
            while c.next:
                c = c.next
            c.next = a

    def insert_after(self, x, y):
        if self.head is None:
            print('list is empty')
            return
        c = self.head
        while c:
            if c.data == x:
                a = Node(y)
                a.next = c.next
                c.next = a
                return # بعد از اولین پیدا شدن، خارج می‌شویم
            c = c.next
        print('not found')

    def insert_before(self, x, y):
        if self.head is None:
            print('list is empty')
            return
        if self.head.data == x:
            self.insert_first(y)
            return
        c = self.head
        while c.next:
            if c.next.data == x:
                a = Node(y)
                a.next = c.next
                c.next = a
                return
            c = c.next
        print('not found')

    def delete_first(self):
        if self.head is None:
            print('list is empty')
            return
        self.head = self.head.next

    def delete_last(self):
        if self.head is None:
            print('list is empty')
            return
        if self.head.next is None:
            self.head = None
            return
        c = self.head
        while c.next.next:
            c = c.next
        c.next = None

    def delete_after(self, x):
        c = self.head
        while c and c.next:
            if c.data == x:
                c.next = c.next.next
                return
            c = c.next
        print('error: x not found or no node after x')

    def delete_before(self, x):
        if self.head is None or self.head.next is None:
            print('error: list too short')
            return
        if self.head.next.data == x:
            self.delete_first()
            return
        c = self.head
        while c.next and c.next.next:
            if c.next.next.data == x:
                c.next = c.next.next
                return
            c = c.next
        print('error not found')

    def delete_x(self, x):
        if self.head is None:
            print('error 0')
            return
        if self.head.data == x:
            self.delete_first()
            return
        c = self.head
        while c.next:
            if c.next.data == x:
                c.next = c.next.next
                return
            c = c.next
        print('error not found')

    def display(self):
        c = self.head
        while c:
            print(c.data, end=" -> ")
            c = c.next
        print("None")

    def find(self, x):
        """جستجوی مقدار x در لیست و بازگرداندن موقعیت (ایندکس) آن"""
        c = self.head
        index = 0
        while c:
            if c.data == x:
                return index  # مقدار پیدا شد، ایندکس را برمی‌گرداند
            c = c.next
            index += 1
        return -1  # اگر مقدار در لیست نبود

    def replace(self, x, y):
        """جایگزین کردن مقدار x با مقدار جدید y"""
        c = self.head
        found = False
        while c:
            if c.data == x:
                c.data = y
                found = True
                # اگر می‌خواهی فقط اولین x تغییر کند، اینجا return بزن
            c = c.next

        if not found:
            print(f"Value {x} not found in the list.")

# ایجاد یک لیست جدید
mylist = LinkedList()

# اضافه کردن مقادیر
mylist.insert_last(10)
mylist.insert_last(20)
mylist.insert_last(30)

print("List elements:")
mylist.display() # خروجی: 10 -> 20 -> 30 -> None

# تست تابع find
pos = mylist.find(20)
print(f"Position of 20: {pos}") # خروجی: 1

# تست تابع replace
mylist.replace(20, 25)
print("After replacement (20 -> 25):")
mylist.display() # خروجی: 10 -> 25 -> 30 -> None