from typing import TypedDict


class Schema1(TypedDict):
    user_name:str
    role:str
    package:int
    company_name:str
    hr_name:str
    subject:str


class Schema2(TypedDict):
    subject:str
    email:str

class Schema3(TypedDict):
    subject:str
    improve_email:str