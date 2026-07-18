from rest_framework import serializers
from .models import PhotoWork


class PhotoWorkSerializer(serializers.ModelSerializer):
    file_url = serializers.SerializerMethodField()

    class Meta:
        model = PhotoWork
        fields = ['id', 'title', 'description', 'work_type', 'image_file', 'video_file', 'file_url', 'created_at']

    def get_file_url(self, obj):
        if obj.work_type == 'image' and obj.image_file:
            return obj.image_file.url
        elif obj.work_type == 'video' and obj.video_file:
            return obj.video_file.url
        return None