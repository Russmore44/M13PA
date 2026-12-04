
from penguin import Penguin

class PenguinObservation(Penguin):
    def __init__(self, sample_number, species, body_mass, bill_length, 
                 bill_depth):
        Penguin.__init__(self, sample_number, species, body_mass)
        self.bill_length = bill_length
        self.bill_depth = bill_depth

    def display_info(self):
        Penguin.display_info(self)
        print(f"Bill Length:   {self.bill_length} mm")
        print(f"Bill Depth:    {self.bill_depth} mm")
