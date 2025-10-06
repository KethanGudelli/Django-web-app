
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from .models import Item
from .forms import SignUpForm
from django.urls import reverse_lazy
from django.shortcuts import render, redirect
from django.contrib.auth import login
from django.shortcuts import render, redirect
from django.contrib.auth.forms import UserCreationForm
from django.contrib import messages

class HomeListView(ListView):
    model = Item
    template_name = 'home.html'
    context_object_name = 'items'
    paginate_by = 10
    ordering = ['-created_at']


class ItemDetailView(DetailView):
    model = Item
    template_name = 'item_detail.html'


class ItemCreateView(LoginRequiredMixin, CreateView):
    model = Item
    fields = ['title', 'description']
    template_name = 'item_form.html'


    def form_valid(self, form):
        form.instance.owner = self.request.user
        return super().form_valid(form)


class ItemUpdateView(LoginRequiredMixin, UserPassesTestMixin, UpdateView):
    model = Item
    fields = ['title', 'description']
    template_name = 'item_form.html'


    def test_func(self):
        item = self.get_object()
        return item.owner == self.request.user


class ItemDeleteView(LoginRequiredMixin, UserPassesTestMixin, DeleteView):
    model = Item
    template_name = 'confirm_delete.html'
    success_url = reverse_lazy('home')
    def test_func(self):
        item = self.get_object()
        return item.owner == self.request.user


# Simple signup view (uses SignUpForm)


def signup_view(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            messages.success(request, "Account created. Please log in.")
            return redirect('login')   # use the name of your login URL
        # if invalid, fall through to re-render form with errors
    else:
        form = UserCreationForm()

    # Always return a response (render the signup template)
    return render(request, 'registration/signup.html', {'form': form})