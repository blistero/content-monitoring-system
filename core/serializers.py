from rest_framework import serializers
from .models import Keyword, ContentItem, Flag


class KeywordSerializer(serializers.ModelSerializer):
    class Meta:
        model = Keyword
        fields = '__all__'


class ContentItemSerializer(serializers.ModelSerializer):
    class Meta:
        model = ContentItem
        fields = '__all__'


class FlagSerializer(serializers.ModelSerializer):
    class Meta:
        model = Flag
        fields = '__all__'

    def validate_status(self, value):
        valid_statuses = ['pending', 'relevant', 'irrelevant']
        if value not in valid_statuses:
            raise serializers.ValidationError("Invalid status")
        return value