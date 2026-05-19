class Cat:
    def __init__(self,name,paws,tail,whiskers,color):
        self.name =name
        self.paws =paws
        self.tail=tail
        self.whiskers = whiskers
        self.color =color
    
    def feed(self):
        print(f"{self.name} says :meow im full")
    def trim(self):
        print(f"{self.name} says : thanks twin im trim")
        
        su=Cat
        su.feed()
        su.trim()
        