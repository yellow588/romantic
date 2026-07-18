from django.db import models
from django.contrib.auth.models import User
from django.core.exceptions import ValidationError
import os


def validate_image_file_size(value):
    filesize = value.size
    if filesize > 5 * 1024 * 1024:  # 5MB
        raise ValidationError("图片文件大小不能超过 5MB")


def validate_video_file_size(value):
    filesize = value.size
    if filesize > 50 * 1024 * 1024:  # 50MB
        raise ValidationError("视频文件大小不能超过 50MB")


class PhotoWork(models.Model):
    WORK_TYPE_CHOICES = [
        ('image', '图片'),
        ('video', '视频'),
    ]

    title = models.CharField(max_length=200, verbose_name="标题")
    description = models.TextField(blank=True, verbose_name="描述")
    work_type = models.CharField(max_length=10, choices=WORK_TYPE_CHOICES, verbose_name="作品类型")
    image_file = models.ImageField(
        upload_to='photos/',
        null=True,
        blank=True,
        verbose_name="图片文件",
        validators=[validate_image_file_size]
    )
    video_file = models.FileField(
        upload_to='videos/',
        null=True,
        blank=True,
        verbose_name="视频文件",
        validators=[validate_video_file_size]
    )
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="创建时间")
    updated_at = models.DateTimeField(auto_now=True, verbose_name="更新时间")

    class Meta:
        verbose_name = "摄影作品"
        verbose_name_plural = "摄影作品"
        ordering = ['-created_at']

    def __str__(self):
        return self.title

    def clean(self):
        # 确保只能上传一种类型的文件
        if self.work_type == 'image' and not self.image_file:
            raise ValidationError({'image_file': '图片作品必须上传图片文件'})
        if self.work_type == 'video' and not self.video_file:
            raise ValidationError({'video_file': '视频作品必须上传视频文件'})

        # 确保不会同时有图片和视频文件
        if self.image_file and self.video_file:
            raise ValidationError('一个作品不能同时包含图片和视频文件')