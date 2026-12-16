from pydantic import BaseModel, EmailStr, AnyUrl, Field, field_validator, computed_field
from typing import List, Dict, Optional, Annotated


class Patient(BaseModel):
    
    name: str
    email: EmailStr
    age: int
    height: float #mtr
    weight: float #kgs
    married: bool
    allergies: List[str]
    contact_details: Dict[str, str]

    @computed_field
    @property
    def bmi(self) -> float:
        bmi = round(self.weight/(self.height**2),2)
        return bmi




def update_patient_data(patient: Patient):
    print(patient.name)
    print(patient.email)
    print(patient.age)
    print(patient.weight)
    print(patient.married)
    print(patient.allergies)
    print(patient.contact_details)
    print('BMI', patient.bmi)
    print('Updated')


patient_info = {'name' : 'Aayush','email': 'abcgyugj@hdfc.com', 'age': '21', 'height':1.8, 'weight': 86, 'married': False, 'allergies': ['pollen', 'dust', 'sun'], 'contact_details': {'Phone No:' : '9878906372'}}

patient1 = Patient(**patient_info)  

update_patient_data(patient1)