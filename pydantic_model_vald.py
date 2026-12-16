from pydantic import BaseModel, EmailStr, AnyUrl, Field, field_validator, model_validator
from typing import List, Dict, Optional, Annotated


class Patient(BaseModel):
    
    name: str
    email: EmailStr
    age: int
    weight: float
    married: bool
    allergies: List[str]
    contact_details: Dict[str, str]

    @model_validator(mode= 'after')
    def validate_emergency_contact(cls, model):
        if model.age >60 and 'emergency' not in model.contact_details:
            raise ValueError('Patients older than 60 must have emergency conatct number')
        else:
            return model




def update_patient_data(patient: Patient):
    print(patient.name)
    print(patient.email)
    print(patient.age)
    print(patient.weight)
    print(patient.married)
    print(patient.allergies)
    print(patient.contact_details)
    print('Updated')





patient_info = {'name' : 'Aayush','email': 'abcgyugj@hdfc.com', 'age': 78, 'weight': 86, 'married': False, 'allergies': ['pollen', 'dust', 'sun'], 'contact_details': {'Phone No:' : '9878906372', 'emergency': '1234567890'}}

patient1 = Patient(**patient_info)  

update_patient_data(patient1)