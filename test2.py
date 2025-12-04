class Pokemon :
  def __init__ (self,entry,name,types,description,is_caught) :
    self.entry = entry
    self.name = name 
    self.types = types
    self.description = description
    self.is_caught = is_caught

  def speak(self) :
    print((self.name)*2)

  def display_details(self):
    print("Entry Number : "+ str(self.entry))
    print("Name : "+ str(self.name))
    print("Type : "+ str(self.types))
    print("Description : "+ str(self.description))
    if self.is_caught == True :
      print(self.name + "has already been caught!")
    else :
      print(self.name + "has not been caught yet")

charmander = Pokemon(4,"Charmander","Fire","The flame on its tail shows the strength of its life-force. If Charmander is weak, the flame also burns weakly.",True)
charmander.speak()
charmander.display_details()