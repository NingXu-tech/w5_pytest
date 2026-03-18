from numpy import exp,array,sum
from numpy.random import randint,choice,uniform

class MonteCarlo:
    def __init__(self,energy,density,temperature=1):
        self.energy=energy
        self.density=array(density)
        self.temperature=1
        self.current_energy=energy(self.density)
    def random_choice(self):
        return choice([-1,1])
    def random_agent(self,density):
        current=0
        particle=randint(sum(density))
        for location,n in enumerate(density):
            current +=n
            if current >particle:
                return location
    def accept_change(self,successor,prior):
        if successor<=prior:
            return True
        return exp(-(successor-prior)/self.temperature)>uniform()
