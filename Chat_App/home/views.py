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
from django.contrib import messages
from django.core.validators import validate_email
from django.core.exceptions import ValidationError

def search_history(request):
    user_email = request.session.get('user_email')
    if not user_email:
        messages.error(request, 'You need to log in to search chat history.')
        return redirect('home')
    
    try:
        user = Login.objects.get(email=user_email)
        query = request.GET.get('q', '').strip()
        
        if query:
            # Search in both question and answer fields
            posts = Answer.objects.filter(
                login=user,
                question_text__icontains=query
            ).union(
                Answer.objects.filter(
                    login=user,
                    answer_text__icontains=query
                )
            ).order_by('-created_at')
        else:
            posts = Answer.objects.filter(login=user).order_by('-created_at')
        
        return render(request, 'home/chat.html', {
            'posts': posts, 
            'user_name': user.name,
            'search_query': query
        })
        
    except Login.DoesNotExist:
        messages.error(request, 'User session expired. Please log in again.')
        return redirect('home')





def logout(request):
    if 'user_email' in request.session:
        del request.session['user_email']
    if 'user_name' in request.session:
        del request.session['user_name']
    if 'user_id' in request.session:
        del request.session['user_id']
    messages.success(request, 'You have been logged out successfully.')
    return redirect('home')

def home(request):
    if request.method == 'POST':
        username = request.POST.get("username", "").strip()
        email = request.POST.get("email", "").strip().lower()
        password = request.POST.get("password", "")
        
        # Validate inputs
        if not username or not email or not password:
            messages.error(request, 'Please provide all required fields.')
            return render(request, 'home/home.html')
        
        # Validate email format
        try:
            validate_email(email)
        except ValidationError:
            messages.error(request, 'Please enter a valid email address.')
            return render(request, 'home/home.html')
        
        # Validate password length
        if len(password) < 8:
            messages.error(request, 'Password must be at least 8 characters long.')
            return render(request, 'home/home.html')
        
        # Check if email already exists in the database
        if Login.objects.filter(email=email).exists():
            messages.error(request, 'Email already exists.')
            return render(request, 'home/home.html')
        
        # Create new user with hashed password
        user = Login(name=username, email=email)
        user.set_password(password)
        user.save()
        
        messages.success(request, 'Account created successfully! Please sign in.')
        return render(request, 'home/home.html')
    else:
        return render(request, 'home/home.html')











def loginUser(request):
    if request.method == 'POST':
        email = request.POST.get('email', '').strip().lower()
        password = request.POST.get('password', '')
        
        # Validate inputs
        if not email or not password:
            messages.error(request, 'Please enter both email and password.')
            return render(request, 'home/home.html')
        
        try:
            user = Login.objects.get(email=email)
            if user.check_password(password) and user.is_active:
                request.session['user_email'] = user.email
                request.session['user_name'] = user.name
                request.session['user_id'] = user.id
                messages.success(request, f'Welcome back, {user.name}!')
                return redirect('answer')
            else:
                messages.error(request, 'Invalid email or password.')
        except Login.DoesNotExist:
            messages.error(request, 'Invalid email or password.')
        
        return render(request, 'home/home.html')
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
        question_text = request.POST.get('question', '').strip()
        user_email = request.session.get('user_email')

        if not question_text:
            messages.error(request, 'Please enter a question.')
            return redirect('answer')

        if user_email:
            try:
                user = Login.objects.get(email=user_email)
            except Login.DoesNotExist:
                messages.error(request, 'User session expired. Please log in again.')
                return redirect('home')
        else:
            messages.error(request, 'You need to log in to ask questions.')
            return redirect('home')

        try:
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
                login=user
            )

            messages.success(request, 'Answer received successfully!')
            
        except Exception as e:
            messages.error(request, f'Error getting response: {str(e)}')
            # Still save the question even if API fails
            answer = Answer.objects.create(
                question_text=question_text,
                answer_text="Sorry, I couldn't get a response right now. Please try again later.",
                login=user
            )

        # Get all posts including the new one for the current user
        posts = Answer.objects.filter(login=user).order_by('-created_at')

        # Render the chat.html template with the updated posts
        return render(request, 'home/chat.html', {'posts': posts, 'user_name': user.name})
    else:
        user_email = request.session.get('user_email')
        if user_email:
            try:
                user = Login.objects.get(email=user_email)
                # Get all posts associated with the logged-in user
                posts = Answer.objects.filter(login=user).order_by('-created_at')
                return render(request, 'home/chat.html', {'posts': posts, 'user_name': user.name})
            except Login.DoesNotExist:
                messages.error(request, 'User session expired. Please log in again.')
                return redirect('home')
        else:
            messages.error(request, 'You need to log in to access the chat.')
            return redirect('home')




