from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.decorators import login_required
from .models import Movie, Comment
from .forms import RegisterForm, CommentForm
from django.db.models import Q
from django.core.paginator import Paginator
from django.shortcuts import render
from .models import Movie 


def movir_list(request):
    movies = Movie.objects.all()

    paginator = Paginator(movies, 3)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    return render(request,'movies/movie_list.html',{'page_obj':page_obj})


def home(request):
    movies = Movie.objects.all()
    query = request.GET.get('q')
    if query:
        movies =  movies.filter(
            Q(title__icontains = query)|
            Q(actors__name__icontains = query)|
            Q(genres__genre__icontains = query)
        ).distinct()
    return render(request, 'home.html', {'movies': movies})


def movie_detail(request, pk):
    movie = get_object_or_404(Movie, pk=pk)
    return render(request, 'movie_detail.html', {'movie': movie})


@login_required
def add_comment(request, pk):
    movie = get_object_or_404(Movie, pk=pk)
    if request.method == 'POST':
        text = request.POST.get('text')
        if text:
            comment = Comment.objects.create(
                text=text,
                author=request.user
            )
            movie.comments.add(comment)
    return redirect('movie_detail', pk=pk)


def register_view(request):
    form = RegisterForm(request.POST or None, request.FILES or None)
    if request.method == 'POST':
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('home')
    return render(request, 'register.html', {'form': form})


def login_view(request):
    error = ''
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        if user:
            login(request, user)
            return redirect('home')
        else:
            error = 'Username yoki password xato!'
    return render(request, 'login.html', {'error': error})


def logout_view(request):
    if request.method == 'POST':
        logout(request)
        return redirect('home')
    return render(request, 'logout.html')