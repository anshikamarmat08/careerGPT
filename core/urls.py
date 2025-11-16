from django.urls import path
from core.views import resume_rewrite_view, jd_analyze_view, match_score_view, interview_generate_view, process_view

urlpatterns = [
    path("resume/rewrite/", resume_rewrite_view),
    path("jd/analyze/", jd_analyze_view),
    path("match/score/", match_score_view),
    path("interview/generate/", interview_generate_view),
    path("process/", process_view),
]
