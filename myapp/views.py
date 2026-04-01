from django.shortcuts import render, redirect
from .models import Candidate, Vote
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required


# Home Page
def home(request):
    return render(request, 'home.html')

# Register Voter
def register(request):
    if request.method == "POST":
        username = request.POST.get('username')
        password = request.POST.get('password')
        phone = request.POST.get('phone')  # phone field

        # Check if username already exists
        if User.objects.filter(username=username).exists():
            return render(request, 'register.html', {
                'error': 'Username already taken'
            })
        
        # Check if phone already exists
        if Vote.objects.filter(phone=phone).exists():
            return render(request, 'register.html', {
                'error': 'Phone number already registered'
            })

        # Create user
        user = User.objects.create_user(
            username=username,
            password=password
        )

        # Create Vote profile with phone
        Vote.objects.create(user=user, phone=phone)

        return render(request, 'credential.html', {
            'username': username,
            'password': password
        })

    return render(request, 'register.html')
# Credential Page
def credential(request):
    return render(request, 'credential.html')

# Login Voter
def voter_login(request):
    if request.method == "POST":
        username = request.POST.get('username')
        password = request.POST.get('password')

        # Authenticate user
        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            return redirect('dashboard')  # Dashboard URL name
        else:
            # Invalid credentials
            return render(request, 'login.html', {
                'error': 'Invalid username or password'
            })

    # GET request
    return render(request, 'login.html')

# Logout
def voter_logout(request):
    logout(request)
    return redirect('home')

# Dashboard
@login_required(login_url='login')
def dashboard(request):
    # Correct field name: Vote model has 'user', not 'voter'
    voter, created = Vote.objects.get_or_create(user=request.user)

    return render(request, 'dashboard.html', {
        'voter': voter
    })

# Vote Page
@login_required(login_url='login')
def vote(request):
    candidates = Candidate.objects.all()
    voter = Vote.objects.get(user=request.user)

    if request.method == "POST":
        candidate_id = request.POST.get('candidate')

        # Check if a candidate is selected
        if not candidate_id:
            return render(request, 'vote.html', {
                'candidates': candidates,
                'message': 'Please select a candidate before submitting.'
            })

        if voter.has_voted:
            return render(request, 'vote.html', {
                'candidates': candidates,
                'message': 'You have already voted'
            })

        # Safe conversion
        candidate = Candidate.objects.get(id=int(candidate_id))
        candidate.votes += 1
        candidate.save()

        voter.has_voted = True
        voter.save()

        return redirect('result')

    return render(request, 'vote.html', {
        'candidates': candidates
    })

# Result Page
def result(request):
    candidates = Candidate.objects.all()
    return render(request, 'result.html', {
        'candidates': candidates
    })