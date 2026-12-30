from fastapi import FastAPI
from pydantic import BaseModel
from datetime import date 
app = FastAPI()
## data structure is a list of dictionaries we can use to stoore key value pairs to be retrieved utilizing the HTTP methods 
## using pydantic which is a python library for data validation, installed as dependency of FastApi
# date allows pydantic to validate calender dates, and reject invalid dates 
class Application(BaseModel):
    company: str
    position: str
    location: str
    status: str
    salary: int
    application_date: date
    job_posting_url: str
    notes: str | None = None


    



## Retrieval fucntion to get the HTTPS GET 
##def get(){
 ##   @
##}