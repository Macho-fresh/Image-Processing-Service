from django.urls import path
from .views import ImageView, BlurImageView, ImageUploadView, CropImageView, FlipImageView, RezizeImageView, RotateImageView, GrayscaleImageView, ConvertImageView, WatermarkImageView

urlpatterns = [
    path('upload-image/', ImageUploadView.as_view()),
    path('view-image/<int:id>/', ImageView.as_view()),

    path('blur-image/<int:id>/', BlurImageView.as_view()),
    path('crop-image/<int:id>/', CropImageView.as_view()),
    path('flip-image/<int:id>/', FlipImageView.as_view()),
    path('resize-image/<int:id>/', RezizeImageView.as_view()),
    path('rotate-image/<int:id>/', RotateImageView.as_view()),
    path('gray-image/<int:id>/', GrayscaleImageView.as_view()),
    path('convert-image/<int:id>/', ConvertImageView.as_view()),
    path('watermark-image/<int:id>/', WatermarkImageView.as_view())
]

