class Stack :
    def __init__(self,limit=100) :
        self.st = []
        self.lim = limit

     # متد اضافه کردن به لیست
    def push (self,x) :
        if len(self.st) >= self.lim : #?
            print ('stack is full')
            return -1
        self.st.append(x)
    
    # متد پاک کردن آخرین عنصر stack
    def pop (self) :
        if len(self.st) == 0 :
            print ('stack is empty')
            return -1
        return self.st.pop()
          # عملیات کندن را پاپ و عملیات پرت کردن را ریترن انجام میدهد

        #   top of item in list
    def peek (self) :
        if len(self.st) == 0 :
            print('stack is empty')
            return -1
        return self.st[-1]
    
    # method show
    def show(self) :
        print(self.st)
    
    # method display : play reversed the list
    def display(self) :
        for i in reversed (self.st) :
            print(i)

    # method find 
    def find(self,f) :
        Found = False
        for i in range (len(self.st)) :
            if self.st[i] == f :
                print(i)
                Found = True
        if not Found :
            print('not found')

    # method replace : هرچی f بود جاش x بذار
    def replace(self,f,x) :
        for i  in range (len(self.st)) :
            if self.st[i] == f :
                self.st[i]=x

    # اولین مقدار f با x عوض میشود
    def replace1(self,f,x) :
        for i  in range (len(self.st)) :
            if self.st[i] == f :
                self.st[i]=x
                return
    
    # اخرین مقدار f با x عوض میشود
    def replace2(self,f,x) :
        for i  in range (len(self.st)-1,-1,-1) :
            if self.st[i] == f :
                self.st[i]=x
                return
    
    # even number in list
    def even(self) :
        for i in range (len(self.st)) :
            if self.st[i] % 2 == 0 :
                print (self.st[i])


# main

if __name__ == "__main__":
    s = Stack(limit=5)
    s.push(11)
    s.push(15)
    s.push(22)
    s.push(25)
    s.push(30)
    s.show()

    print("Peek:", s.peek())
    print("Pop:", s.pop())
    print("After pop:")
    s.show()

    print("\nEven numbers:")
    s.even()

    print("\nFind 15:")
    s.find(15)

    print("\nReplace 15 with 99:")
    s.replace1(15, 99)
    s.show()