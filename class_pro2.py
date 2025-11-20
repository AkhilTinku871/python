class calculator:
    def __init__(self,n):
        self.n=n
    def cube(self):
        print(f"the cube is{self.n*self.n*self.n}")
        
    def square(self):
        print(f"square is{self.n*self.n}")
a=calculator(4)
a.square()
a.cube()