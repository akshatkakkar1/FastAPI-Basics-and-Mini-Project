from pydantic import BaseModel,EmailStr,AnyUrl,Field
from typing import List,Dict,Optional,Annotated

class Patient(BaseModel):

    name: str
    email: EmailStr
    linkedin_url: AnyUrl = None
    age: int
    weight: float=Field(gt=0)
    married: bool
    allergies: Optional[List[str]] = None
    contact_details: Dict[str,str]


def insert_patient_data(patient: Patient):

    print(patient.name)
    print(patient.age)
    print('inserted')

patient_info={'name':'John Doe','email':'johndoe@=example.com','linkedin_url':'https://www.linkedin.com/in/johndoe','age':30,'weight':70.5,'married':False,'allergies':['pollen','nuts'],
              'contact_details':{'email':'johndoe@example.com'}}
patient1= Patient(**patient_info)
insert_patient_data(patient1)