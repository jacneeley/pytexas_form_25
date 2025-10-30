from django.db import models

class UserResponse(models.Model):
    f_name = models.TextField(max_length=50)
    l_name = models.TextField(max_length=50)
    email = models.TextField(max_length=50)
    question_a = models.CharField(max_length=10)
    

    def __repr__(self):
        return self.__str__()
    
    def __str__(self):
       return f"UserResponse: [{self.f_name}, {self.l_name}, {self.email}, {self.question_a}]" 

    

## maybe create a question class that admins can use
## create a question
## declare an answer type (radio, checkbox, text input)