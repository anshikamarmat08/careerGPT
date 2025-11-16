from rest_framework.response import Response
from rest_framework.decorators import api_view
from core.serializers import TextRequestSerializer, MatchRequestSerializer, ProcessRequestSerializer
from core.services.resume_service import resume_rewrite
from core.services.jd_service import jd_analyze
from core.services.match_service import compute_match
from core.services.interview_service import generate_interview_questions
from core.orchestrator.pipeline import run_full_pipeline

@api_view(['POST'])
def resume_rewrite_view(request):
    serializer = TextRequestSerializer(data=request.data)
    serializer.is_valid(raise_exception=True)
    text = serializer.validated_data['text']
    return Response(resume_rewrite(text))

@api_view(['POST'])
def jd_analyze_view(request):
    serializer = TextRequestSerializer(data=request.data)
    serializer.is_valid(raise_exception=True)
    text = serializer.validated_data['text']
    return Response(jd_analyze(text))

@api_view(['POST'])
def match_score_view(request):
    serializer = MatchRequestSerializer(data=request.data)
    serializer.is_valid(raise_exception=True)
    data = serializer.validated_data
    return Response(compute_match(data["resume_skills"], data["jd_required"], data.get("jd_preferred", [])))

@api_view(['POST'])
def interview_generate_view(request):
    serializer = TextRequestSerializer(data=request.data)
    serializer.is_valid(raise_exception=True)
    text = serializer.validated_data['text']
    return Response(generate_interview_questions(text, ""))

@api_view(['POST'])
def process_view(request):
    serializer = ProcessRequestSerializer(data=request.data)
    serializer.is_valid(raise_exception=True)
    data = serializer.validated_data
    result = run_full_pipeline(data["resume_text"], data["jd_text"])
    return Response(result)
