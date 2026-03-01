from django.shortcuts import render, redirect
from .models import Login,Answer
from gradio_client import Client
from .forms import HadithForm
from django.shortcuts import render
from django.http import HttpResponse
from .models import Answer
from django.shortcuts import render, get_object_or_404
from django.shortcuts import render, redirect
from django.http import HttpResponse
from .models import Answer, Login
from gradio_client import Client
from django.contrib.auth.decorators import login_required
from django.contrib.auth import authenticate, login





from django.shortcuts import render
from .models import Login

def home(request):
    if request.method == 'POST':
        username = request.POST.get("username")
        email = request.POST.get("email")
        password = request.POST.get("password")
        
        # Check if email already exists in the database
        if Login.objects.filter(email=email).exists():
            return render(request, 'home/home.html', {'error_message': 'Email already exists.'})
        
        # Save the new user if email is unique
        if username and email and password:
            data = Login(name=username, email=email, password=password)
            data.save()
            return render(request, 'home/home.html')
        else:
            return render(request, 'home/home.html', {'error_message': 'Please provide all required fields.'})
    else:
        return render(request, 'home/home.html')











def loginUser(request ):
    if request.method == 'POST':
        email = request.POST.get('email')
        password = request.POST.get('password')


        logins=Login.objects.all()
     

        user = Login.objects.filter(email=email, password=password).first()
        if user is not None:

            request.session['user_email'] = user.email
            return redirect('answer')

        else:
            
            # Login failed
            return render(request, 'home/home.html', {'return_url': 'Invalid email or password.'})
            # return redirect('login')
    else:
        return render(request, 'home/home.html')


# ###الفانكشن الصح اهي
# def answer(request):
#     if request.method == 'POST':
#         question_text = request.POST.get('question', '')
#         user_email = request.session.get('user_email')
#         # user_email = request.session.get('user_email')
#         # user_email = request.user.email 
#         # x=request.user
#         print(user_email)
#         print(2222)
#         if user_email:
#             # user = user_email
#             user = Login.objects.get(email=user_email)
#             # Use the client to send the question and get the answer from the API
#             client = Client("Mohamed-Maher/Hadith-QA-System")
#             result = client.predict(
#                 question=question_text,
#                 api_name="/predict"
#             )
            
#             # Save the question, answer, and user's login in the database
#             answer = Answer.objects.create(
#                 question_text=question_text,
#                 answer_text=result,
#                 login=user_email  # Use the authenticated user directly
#             )

#             # Get all posts including the new one
#             posts = Answer.objects.all()

#             # Render the chat.html template with the updated posts
#             return render(request, 'home/chat.html', {'posts': posts})
#         else:
#             # Handle unauthenticated user
#             return HttpResponse("You need to log in to ask questions.")
#     else:
#         # Handle GET requests, if any
#         return HttpResponse("This endpoint only accepts POST requests.")




from django.shortcuts import render, HttpResponse
from .models import Answer, Login

def answer(request):
    if request.method == 'POST':
        question_text = request.POST.get('question', '')
        user_email = request.session.get('user_email')

        if user_email:
            try:
                user = Login.objects.get(email=user_email)
            except Login.DoesNotExist:
                return HttpResponse("User does not exist.")  # Handle case where user is not found
        else:
            return HttpResponse("You need to log in to ask questions.")

        # Use the client to send the question and get the answer from the API
        client = Client("Mohamed-Maher/Hadith-QA-System")
        result = client.predict(
            question=question_text,
            api_name="/predict"
        )

        # Save the question, answer, and user's login in the database
        answer = Answer.objects.create(
            question_text=question_text,
            answer_text=result,
            login=user  # Assign the Login instance to the login field
        )

        # Get all posts including the new one for the current user
        posts = Answer.objects.filter(login=user)

        # Render the chat.html template with the updated posts
        return render(request, 'home/chat.html', {'posts': posts})
    else:
        user_email = request.session.get('user_email')
        if user_email:
            try:
                user = Login.objects.get(email=user_email)
            except Login.DoesNotExist:
                return HttpResponse("User does not exist.")  # Handle case where user is not found

            # Get all posts associated with the logged-in user
            posts = Answer.objects.filter(login=user)
        else:
            posts = Answer.objects.none()  # No posts if user not logged in

        # Render the chat.html template with the posts
        return render(request, 'home/chat.html', {'posts': posts})




