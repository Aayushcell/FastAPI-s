from pydantic import BaseModel, EmailStr, AnyUrl, Field, field_validator 
from typing import List, Dict, Optional, Annotated


class Patient(BaseModel):
    
    name: str
    email: EmailStr
    age: int
    weight: float
    married: bool
    allergies: List[str]
    contact_details: Dict[str, str]

    @field_validator('email')
    @classmethod
    def email_vaildator(cls, value):
        valid_domains = ['hdfc.com', 'icici.com']
        #abc@gmail.com
        domain_name = value.split('@')[-1]
        if domain_name not in valid_domains:
            raise ValueError('Not a valid email id')
        
        return value

    @field_validator('name')
    @classmethod
    def transform_name(cls, value):
        return value.upper()

    @field_validator('age', mode='after')
    @classmethod
    def validate_age(cls, value):
        if 0<value<100:
            return value
        else:
            raise ValueError('age should between 0 to 100') 



def update_patient_data(patient: Patient):
    print(patient.name)
    print(patient.email)
    print(patient.age)
    print(patient.weight)
    print(patient.married)
    print(patient.allergies)
    print(patient.contact_details)
    print('Updated')


patient_info = {'name' : 'Aayush','email': 'abcgyugj@hdfc.com', 'age': '21', 'weight': 86, 'married': False, 'allergies': ['pollen', 'dust', 'sun'], 'contact_details': {'Phone No:' : '9878906372'}}

patient1 = Patient(**patient_info)  

update_patient_data(patient1)