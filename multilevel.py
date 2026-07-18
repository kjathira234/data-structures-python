class CSE:
    def computer(self):
            print("Here you can learn hardware and software")
class IT(CSE):
    def software(self):
        print("Here you can build software tools and application")
class AI(IT):
    def machinelearning(self):
        print("Here you can develop ML Alogorithms")
obj1=AI()
print(obj1.computer()) 
print(obj1.software())
print(obj1.machinelearning())               