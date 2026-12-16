from pydantic import BaseModel

class Address(BaseModel):
    city:str
    state: str
    pincode: str

class Patient(BaseModel):
    name: str
    gender: str
    age: int
    address: Address


address_dict = {'city': 'gurgoan', 'state': 'Harayana', 'pincode': '122001'}

address1 = Address(**address_dict)

patient_dict = {'name': 'Aayush', 'gender': 'Male', 'age': 21, 'address': address1}

patient1 = Patient(**patient_dict)


temp = patient1.model_dump()

print(temp)
print(type(temp))