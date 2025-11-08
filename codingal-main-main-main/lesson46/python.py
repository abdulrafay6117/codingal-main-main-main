class animal:
    def __init__(self, n, w, s):
        self.name = n
        self.weight = w
        self.sound = s
    
    def intro(self):
        print(f"This is {self.name}. It weighs {self.weight} kg and it makes {self.sound} sound.")

    def __del__(self):
        print(f"{self.name} object is being deleted.")  

a1 = animal("Dog", 10, "Bark")
a2 = animal("Cat", 5, "Meow")
a3 = animal("Cow", 50, "Moo")

a1.intro()
a2.intro()
a3.intro()