class rectangle ():
    def __init__(self,l,w):
        self.l=l
        self.w=w
    def area (self):
        result=self.l*self.w
        print (f"area of rectangle is {result}")
object1=rectangle(4,9)
object1.area()