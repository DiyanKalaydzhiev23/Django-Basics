from django.http import HttpRequest, HttpResponse
from django.shortcuts import render, redirect
from django.urls import reverse_lazy
from django.views.generic import DetailView, DeleteView

from profiles.forms import ProfileForm
from profiles.utils import get_profile


def login_view(request: HttpRequest) -> HttpResponse:
    profile = get_profile()

    if profile:
        return redirect('albums:home')

    form = ProfileForm(request.POST or None)

    if form.is_valid():
        form.save()
        return redirect('albums:home')

    context = {
        "form": form,
    }

    return render(request, 'profiles/home-no-profile.html', context)


class ProfileDetailView(DetailView):
    template_name = 'profiles/profile-details.html'

    def get_object(self, queryset=None):
        return get_profile()

    def get_context_data(self, **kwargs):
        kwargs.update({
            "albums_count": self.object.albums.count(),
        })
        return super().get_context_data(**kwargs)


class ProfileDeleteView(DeleteView):
    template_name = 'profiles/profile-delete.html'
    success_url = reverse_lazy('profiles:login')

    def get_object(self, queryset=None):
        return get_profile()
