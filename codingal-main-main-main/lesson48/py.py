class circle:
    def __init__(self, r):
        self.r = r
        self._magic = 'haha'
    def area(self):
        print(f'the area is {3.14*self.r*self.r}')

    def domagic(self):
        print('self._magic')  


class square:
    def __init__(self, r):
        self.r = r

    def area(self):
        print(f'the area is {self.r*self.r}') 

c1 = circle(5)
s1 = square(5)


c1.area()
c1.domagic()
c1._magic = 'haha'