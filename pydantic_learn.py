# problems in python solved by pydantic:
# 1. data validation
# 2. type validation

# above problems are solved by the library pydantic by creating pydantic model/class of thier ideal schema

# example as below:

from pydantic import BaseModel, EmailStr, AnyUrl, Field # anyurl is to check the type of url whther it is in correct format or not, Field is for custom data validation and for metadata and for default value also
from typing import List, Dict, Optional, Annotated # Annotated used for meta data

# creating class

class Patient(BaseModel):
    # define ideal schema here

    # name: str = Field(max_length=50) in place of this we wil going to write it in the below formt
    name: Annotated[str, Field(max_length=50, title='Name of the patient', description='write the name of a patient which should be less that 50 characters', examples=['Aayush','Piyush'], strict= str)] # strict is used to prevent the type conversion
    email: EmailStr
    age: int = Field(gt =0, lt= 60) # field is used for custom data validation and it is also used to match meta data used along with Annotated
    weight: float = Field(gt = 0)
    married: Optional[bool]= False # optional is to make the data field optional not permanently required to fill during the filling of patient details and None/False is the default value of this field and we can have any field with default value by this method not only wiht opional we can have any default value of the same data type
    allergies: List[str] = Field(max_length= 5)  # why in this we havn't kept the list in this way but in the given way and same with dict because we just dont want the data to be defined as list but also the content inside it should be string kind of 2 level authentication of a data same with a dict below
    contact_details: Dict[str, str]


def insert_patient_data(patient: Patient):
    print(patient.name)
    print(patient.email)
    print(patient.age)
    print(patient.weight)
    print(patient.married)
    print(patient.allergies)
    print(patient.contact_details)
    print('Inserted')


def update_patient_data(patient: Patient):
    print(patient.name)
    print(patient.email)
    print(patient.age)
    print(patient.weight)
    print(patient.married)
    print(patient.allergies)
    print(patient.contact_details)
    print('Updated')


patient_info = {'name' : 'Aayush','email': 'abcgyugj@gmail.com', 'age': 21, 'weight': 86, 'married': False, 'allergies': ['pollen', 'dust', 'sun'], 'contact_details': {'Phone No:' : '9878906372'}}

patient1 = Patient(**patient_info) # object of the pydantic class that we hae made above so we can remove the params and add these object class in the parameters of the class 

update_patient_data(patient1)