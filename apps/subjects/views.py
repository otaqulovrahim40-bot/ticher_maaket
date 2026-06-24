from django.shortcuts import render, get_object_or_404, redirect
from django.views import View
from .models import Subject


class HomeView(View):
    """Homepage: show all subjects as cards."""
    template_name = 'home.html'

    def get(self, request):
        subjects = Subject.objects.filter(is_active=True).order_by('order', 'name')
        return render(request, self.template_name, {'subjects': subjects})


class SubjectListView(View):
    """List all active subjects."""
    template_name = 'subjects/list.html'

    def get(self, request):
        subjects = Subject.objects.filter(is_active=True).order_by('order', 'name')
        return render(request, self.template_name, {'subjects': subjects})
