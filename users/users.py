from pydantic import BaseModel
from typing import Optional


class User(BaseModel):

    name:str
    email:str

    age:Optional[int]=None
    phone:Optional[str]=None
    address:Optional[str]=None