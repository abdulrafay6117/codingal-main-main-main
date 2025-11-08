from abc import ABC

class sweet (ABC):

    def introduce(self):
        pass
    

    def power(self):
        pass
    

    class small_sweet("sweet"):
        
        def introduce(self):
            print("i am a big sweet.")

        def power(self):
            print("power method body")    