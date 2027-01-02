from fastapi import FastAPI
from pydantic import BaseModel, AnyHttpUrl
from datetime import date 
from decimal import Decimal
from enum import Enum
app = FastAPI()
## data structure is a list of dictionaries we can use to stoore key value pairs to be retrieved utilizing the HTTP methods 
## using pydantic which is a python library for data validation, installed as dependency of FastApi
# date allows pydantic to validate calender dates, and reject invalid dates 
# decimal allows us to be more exact for salary amount 
# AnyHttpUrl allows us to have no max length and use Http and Https


#Using Enum to set restrictions on values to be used in pydantic model for specified fields 

class ApplicationStatus(str, Enum):
    APPLIED = "Applied"
    OA = "OA"
    INTERVIEWINGR1 = "Round1"
    INTERVIEWINGR2 = "Round2"
    INTERVIEWINGR3 = "Round3"
    OFFER = "Offer"
    REJECTED = "Rejected"
    INPROGRESS = "In Progress"



class InternApplication(BaseModel):
    company: str
    position: str
    location: str
    status: ApplicationStatus
    salary: Decimal | None = None
    application_date: date
    job_posting_url: AnyHttpUrl | None = None
    notes: str | None = None

    



## Retrieval fucntion to get the HTTPS GET 
##def get(){
 ##   @
##}