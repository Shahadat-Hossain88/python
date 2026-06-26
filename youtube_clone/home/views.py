from django.shortcuts import render
from django.views import View
from django.db.models import F, ExpressionWrapper, FloatField, DurationField
from django.db.models.functions import Now, ExtractDay

from .models import TagTitles
from contents.models import Channel, VideoContent

# Create your views here.

class HomeView(View):
    def get(self, request):
        titles = ['Shorts', 'Recent-Videos', 'Playlists form view function']


        tag_names = TagTitles.objects.all()
        videos = (
            VideoContent.objects.filter(
                video_type=VideoContent.VideoTypeChoices.GENERAL_VIDEO)
            .annotate(
                days_since_upload=ExtractDay(
                    Now() - F('uploaded_at'),
                    output_field=DurationField()
                ),
                views_in_thousands=ExpressionWrapper(
                    F('views_count') / 1000.0,
                    output_field=FloatField()
                )
            )
        ).order_by('-uploaded_at')[:3]

        shorts = (
            VideoContent.objects.filter(
                video_type= VideoContent.VideoTypeChoices.SHORT_VIDEO)
            .annotate(
                views_in_thousands=ExpressionWrapper(
                    F('views_count') / 1000.0,
                    output_field=FloatField()
                )
            ).all()
        )

        return render(request, 'html/home.html',
                      {'titles':titles,
                       'top_button_names': tag_names,
                       'videos': videos,
                       'shorts': shorts
                       }
                      )