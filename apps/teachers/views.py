from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.utils.decorators import method_decorator
from django.views import View
from django.db.models import Q

from .models import Teacher
from .forms import TeacherForm
from apps.subjects.models import Subject


class TeacherListView(View):
    """List teachers with optional subject/level/search filters."""
    template_name = 'teachers/list.html'

    def get(self, request):
        teachers = Teacher.objects.filter(is_active=True).select_related('subject')

        # --- Filters ---
        subject_slug = request.GET.get('subject', '')
        level = request.GET.get('level', '')
        query = request.GET.get('q', '').strip()

        if subject_slug:
            teachers = teachers.filter(subject__slug=subject_slug)
        if level:
            teachers = teachers.filter(level=level)
        if query:
            teachers = teachers.filter(
                Q(full_name__icontains=query) |
                Q(description__icontains=query) |
                Q(subject__name__icontains=query)
            )

        subjects = Subject.objects.filter(is_active=True).order_by('order', 'name')
        level_choices = Teacher.LEVEL_CHOICES

        context = {
            'teachers': teachers,
            'subjects': subjects,
            'level_choices': level_choices,
            'current_subject': subject_slug,
            'current_level': level,
            'query': query,
            'total_count': teachers.count(),
        }
        return render(request, self.template_name, context)


class TeacherDetailView(View):
    """Display full teacher profile."""
    template_name = 'teachers/detail.html'

    def get(self, request, pk):
        teacher = get_object_or_404(Teacher, pk=pk, is_active=True)
        # Related teachers in same subject
        related = Teacher.objects.filter(
            subject=teacher.subject,
            is_active=True
        ).exclude(pk=pk).order_by('-rating')[:3]

        context = {
            'teacher': teacher,
            'related_teachers': related,
            'star_range': range(1, 6),
        }
        return render(request, self.template_name, context)


@method_decorator(login_required, name='dispatch')
class TeacherCreateView(View):
    """Create a new teacher (admin only)."""
    template_name = 'teachers/form.html'

    def dispatch(self, request, *args, **kwargs):
        if not request.user.is_admin_role:
            messages.error(request, 'You do not have permission to add teachers.')
            return redirect('subjects:home')
        return super().dispatch(request, *args, **kwargs)

    def get(self, request):
        form = TeacherForm()
        return render(request, self.template_name, {'form': form, 'action': 'Add Teacher'})

    def post(self, request):
        form = TeacherForm(request.POST, request.FILES)
        if form.is_valid():
            teacher = form.save()
            messages.success(request, f'Teacher "{teacher.full_name}" added successfully!')
            return redirect('teachers:detail', pk=teacher.pk)
        return render(request, self.template_name, {'form': form, 'action': 'Add Teacher'})


@method_decorator(login_required, name='dispatch')
class TeacherUpdateView(View):
    """Edit an existing teacher (admin only)."""
    template_name = 'teachers/form.html'

    def dispatch(self, request, *args, **kwargs):
        if not request.user.is_admin_role:
            messages.error(request, 'You do not have permission to edit teachers.')
            return redirect('subjects:home')
        return super().dispatch(request, *args, **kwargs)

    def get(self, request, pk):
        teacher = get_object_or_404(Teacher, pk=pk)
        form = TeacherForm(instance=teacher)
        return render(request, self.template_name, {
            'form': form,
            'teacher': teacher,
            'action': f'Edit {teacher.full_name}',
        })

    def post(self, request, pk):
        teacher = get_object_or_404(Teacher, pk=pk)
        form = TeacherForm(request.POST, request.FILES, instance=teacher)
        if form.is_valid():
            teacher = form.save()
            messages.success(request, f'Teacher "{teacher.full_name}" updated!')
            return redirect('teachers:detail', pk=teacher.pk)
        return render(request, self.template_name, {
            'form': form,
            'teacher': teacher,
            'action': f'Edit {teacher.full_name}',
        })


@method_decorator(login_required, name='dispatch')
class TeacherDeleteView(View):
    """Delete a teacher (admin only)."""
    template_name = 'teachers/confirm_delete.html'

    def dispatch(self, request, *args, **kwargs):
        if not request.user.is_admin_role:
            messages.error(request, 'You do not have permission to delete teachers.')
            return redirect('subjects:home')
        return super().dispatch(request, *args, **kwargs)

    def get(self, request, pk):
        teacher = get_object_or_404(Teacher, pk=pk)
        return render(request, self.template_name, {'teacher': teacher})

    def post(self, request, pk):
        teacher = get_object_or_404(Teacher, pk=pk)
        name = teacher.full_name
        teacher.delete()
        messages.success(request, f'Teacher "{name}" has been deleted.')
        return redirect('teachers:list')
