from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required

from .forms import ProfileForm


@login_required
def profile_setup_view(request):

    profile = None

    if hasattr(request.user, 'profile'):
        profile = request.user.profile

    if request.method == 'POST':

        form = ProfileForm(
            request.POST,
            instance=profile
        )

        if form.is_valid():

            profile = form.save(commit=False)

            profile.user = request.user

            profile.save()

            form.save_m2m()

            return redirect('dashboard')

    else:

        form = ProfileForm(instance=profile)

    return render(
        request,
        'profiles/profile_setup.html',
        {'form': form}
    )