# Consignment Class

class Consignment:
    sender_counter = {}
    def __init__(self,sender_id,location_id,suburb,parcel_count):
        self.sender_id = sender_id
        self.location_id = location_id
        self.suburb = suburb
        self.parcel_count = parcel_count
        self.consignment_id = self.generate_consignment_id()

    # method to generate consignment
    def generate_consignment_id(self):
        if self.sender_id in self.sender_counter:
            self.sender_counter[self.sender_id] += 1
        else:
            self.sender_counter[self.sender_id] = 1
        return f'{self.sender_id}-{self.sender_counter[self.sender_id]:04d}'


