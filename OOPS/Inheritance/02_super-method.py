class parent:
    def __init__(self):
        self.a=10
class child(parent):
    def __init__(self):
        self.b=20
        # parent.__init__(self)  #callig parent constructor 
        super().__init__()

ob=child()
print(ob.b)
print(ob.a)