class Camera:
    def click(self):
        print("Photo taken")

class Phone:
    def call(self):
        print("Calling")

class Smartphone(Camera, Phone):
    pass

s = Smartphone()
s.click()
s.call()