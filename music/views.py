from django.shortcuts import render
from django.core.files.storage import FileSystemStorage
from deepface import DeepFace
import random
import os

# Music library based on emotions
MUSIC_LIBRARY = {
    'happy': [
        {'title': 'Happy - Pharrell Williams', 'url': 'https://www.youtube.com/watch?v=ZbZSe6N_BXs', 'emoji': '😊'},
        {'title': 'Can\'t Stop the Feeling - Justin Timberlake', 'url': 'https://www.youtube.com/watch?v=ru0K8uYEZWw', 'emoji': '🎵'},
        {'title': 'Uptown Funk - Bruno Mars', 'url': 'https://www.youtube.com/watch?v=OPf0YbXqDm0', 'emoji': '🎶'},
    ],
    'sad': [
        {'title': 'Someone Like You - Adele', 'url': 'https://www.youtube.com/watch?v=hLQl3WQQoQ0', 'emoji': '😢'},
        {'title': 'The Night We Met - Lord Huron', 'url': 'https://www.youtube.com/watch?v=KtlgYxa6BMU', 'emoji': '🎵'},
        {'title': 'Fix You - Coldplay', 'url': 'https://www.youtube.com/watch?v=k4V3Mo61fJM', 'emoji': '🎶'},
    ],
    'angry': [
        {'title': 'Lose Yourself - Eminem', 'url': 'https://www.youtube.com/watch?v=_Yhyp-_hX2s', 'emoji': '😠'},
        {'title': 'Eye of the Tiger - Survivor', 'url': 'https://www.youtube.com/watch?v=btPJPFnesV4', 'emoji': '🎵'},
        {'title': 'Numb - Linkin Park', 'url': 'https://www.youtube.com/watch?v=kXYiU_JCYtU', 'emoji': '🎶'},
    ],
    'neutral': [
        {'title': 'Weightless - Marconi Union', 'url': 'https://www.youtube.com/watch?v=UfcAVejslrU', 'emoji': '😐'},
        {'title': 'Clair de Lune - Debussy', 'url': 'https://www.youtube.com/watch?v=CvFH_6DNRCY', 'emoji': '🎵'},
        {'title': 'Lofi Hip Hop Radio', 'url': 'https://www.youtube.com/watch?v=jfKfPfyJRdk', 'emoji': '🎶'},
    ],
    'fear': [
        {'title': 'Breathe - Pink Floyd', 'url': 'https://www.youtube.com/watch?v=vxKT8Ck6Eo8', 'emoji': '😨'},
        {'title': 'The Sound of Silence - Simon & Garfunkel', 'url': 'https://www.youtube.com/watch?v=4zLfCnGVeL4', 'emoji': '🎵'},
        {'title': 'Mad World - Gary Jules', 'url': 'https://www.youtube.com/watch?v=4N3N1MlvVc4', 'emoji': '🎶'},
    ],
    'surprise': [
        {'title': 'Bohemian Rhapsody - Queen', 'url': 'https://www.youtube.com/watch?v=fJ9rUzIMcZQ', 'emoji': '😮'},
        {'title': 'Counting Stars - OneRepublic', 'url': 'https://www.youtube.com/watch?v=hT_nvWreIhg', 'emoji': '🎵'},
        {'title': 'Wake Me Up - Avicii', 'url': 'https://www.youtube.com/watch?v=IcrbM1l_BoI', 'emoji': '🎶'},
    ],
    'disgust': [
        {'title': 'Comfortably Numb - Pink Floyd', 'url': 'https://www.youtube.com/watch?v=_FrOQC-zEog', 'emoji': '🤢'},
        {'title': 'Creep - Radiohead', 'url': 'https://www.youtube.com/watch?v=XFkzRNyygfk', 'emoji': '🎵'},
        {'title': 'In the End - Linkin Park', 'url': 'https://www.youtube.com/watch?v=eVTXPUF4Oz4', 'emoji': '🎶'},
    ],
}

EMOTION_COLORS = {
    'happy': '#FFD700',
    'sad': '#4169E1',
    'angry': '#FF4500',
    'neutral': '#808080',
    'fear': '#800080',
    'surprise': '#FF69B4',
    'disgust': '#228B22',
}

EMOTION_MESSAGES = {
    'happy': "You're glowing! Here's some music to match your vibe! 🌟",
    'sad': "It's okay to feel sad. Here's some music to comfort you 💙",
    'angry': "Channel that energy! Here's some powerful music 🔥",
    'neutral': "Calm and composed! Here's some relaxing music 🎵",
    'fear': "Take a deep breath. Here's some soothing music 🌊",
    'surprise': "Wow moment! Here's some exciting music 🎉",
    'disgust': "Here's some music to clear your mind 🌿",
}

def index(request):
    context = {}

    if request.method == 'POST' and request.FILES.get('image'):
        uploaded_file = request.FILES['image']
        fs = FileSystemStorage()
        filename = fs.save(uploaded_file.name, uploaded_file)
        file_path = fs.path(filename)
        file_url = fs.url(filename)

        try:
            # Detect emotion
            result = DeepFace.analyze(
                img_path=file_path,
                actions=['emotion'],
                enforce_detection=False
            )

            emotion = result[0]['dominant_emotion'].lower()
            emotion_scores = result[0]['emotion']

            # Get music for emotion
            songs = MUSIC_LIBRARY.get(emotion, MUSIC_LIBRARY['neutral'])
            recommended_song = random.choice(songs)

            context = {
                'emotion': emotion.upper(),
                'emotion_color': EMOTION_COLORS.get(emotion, '#808080'),
                'emotion_message': EMOTION_MESSAGES.get(emotion, ''),
                'song': recommended_song,
                'all_songs': songs,
                'image_url': file_url,
                'emotion_scores': {k: round(v, 1) for k, v in emotion_scores.items()},
            }

        except Exception as e:
            context = {'error': f'Could not detect emotion. Please upload a clear face image. ({str(e)})'}

    return render(request, 'index.html', context)