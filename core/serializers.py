from rest_framework import serializers

class TextRequestSerializer(serializers.Serializer):
    text = serializers.CharField()

class MatchRequestSerializer(serializers.Serializer):
    resume_skills = serializers.ListField(child=serializers.CharField())
    jd_required = serializers.ListField(child=serializers.CharField())
    jd_preferred = serializers.ListField(child=serializers.CharField(), required=False)

class ProcessRequestSerializer(serializers.Serializer):
    resume_text = serializers.CharField()
    jd_text = serializers.CharField()
    options = serializers.DictField(required=False)
