from .users import User


class UserBuilder:

    def __init__(self):

        self.data={}

    def set_name(self,name):

        self.data["name"]=name
        return self

    def set_email(self,email):

        self.data["email"]=email
        return self

    def set_age(self,age):

        self.data["age"]=age
        return self

    def set_phone(self,phone):

        self.data["phone"]=phone
        return self

    def set_address(self,address):

        self.data["address"]=address
        return self

    def build(self):

        return User(**self.data)