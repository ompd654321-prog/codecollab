from django.shortcuts import render, redirect
from .models import Room
from questions.models import Question
import random
import string


def create_room(request):

    room_code = None

    if request.method == "POST":

        language = request.POST.get("language")
        timer = request.POST.get("timer")

        room_code = ''.join(
            random.choices(
                string.ascii_uppercase + string.digits,
                k=5
            )
        )

        question = Question.objects.first()

        Room.objects.create(
            room_code=room_code,
            host=request.user,
            question=question,
            language=language,
            timer=timer
        )

    return render(
        request,
        'create_room.html',
        {'room_code': room_code}
    )


def join_room(request):

    success = None

    if request.method == "POST":

        room_code = request.POST.get("room_code")

        room = Room.objects.filter(
            room_code=room_code
        ).first()

        if room:
            return redirect('/room/' + room_code)

        else:
            success = "Room Not Found"

    return render(
        request,
        'join_room.html',
        {'success': success}
    )


def room_lobby(request, room_code):

    room = Room.objects.get(
        room_code=room_code
    )

    return render(
        request,
        'room_lobby.html',
        {'room': room}
    )