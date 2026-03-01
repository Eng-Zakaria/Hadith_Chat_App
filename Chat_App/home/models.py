from django.db import models
from django.contrib.auth.models import AbstractUser
from django.db import models
from django.contrib.auth.models import User
from django.contrib.auth.hashers import make_password, check_password

# Create your models here.
class Login(models.Model):

    # post = models.ForeignKey(Post, related_name='comments', on_delete=models.CASCADE)
    name = models.CharField(max_length=55)
    email = models.EmailField(unique=True, max_length=254)
    password = models.CharField(max_length=255)  # Increased length for hashed passwords
    date_added = models.DateTimeField(auto_now_add=True)
    is_active = models.BooleanField(default=True)

    def set_password(self, raw_password):
        self.password = make_password(raw_password)

    def check_password(self, raw_password):
        return check_password(raw_password, self.password)

    def __str__(self):
        return self.email
    

    class Meta:
        ordering = ['date_added'] 


# class Answer(models.Model):

#     # user = models.ForeignKey(Login, on_delete=models.CASCADE) 
#     question_text = models.CharField(max_length=255,null=True)
#     answer_text = models.TextField()
#     # username=models.ForeignKey(Login,on_delete=models.CASCADE)
#     user_email = models.ForeignKey(Login, on_delete=models.CASCADE) 


#     def __str__(self):
#         return self.question_text





class Answer(models.Model):
    login = models.ForeignKey(Login,related_name='question' ,on_delete=models.CASCADE , null=False)
    question_text = models.TextField(null=True)  # Changed to TextField for longer questions
    answer_text = models.TextField()  # Changed to TextField for longer answers
    created_at = models.DateTimeField(auto_now_add=True)  # Added timestamp
    is_favorite = models.BooleanField(default=False)  # Added favorite feature

    def __str__(self):
        return f"Answer by {self.login.name}"  # Use login.name instead of user.username

    class Meta:
        ordering = ['-created_at']  # Order by newest first
    #

    # def __str__(self):
    #     return f"Answer by {self.user.username}"
