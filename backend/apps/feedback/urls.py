from django.urls import path

from .views import (
    FeedbackCreateAPIView,
    MyFeedbackListAPIView,
)

urlpatterns = [
    path('', FeedbackCreateAPIView.as_view(), name='feedback-create'),
    path('my/', MyFeedbackListAPIView.as_view(), name='my-feedback'),
]