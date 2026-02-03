from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

from .jobs import create_job, JOB_STORE
from pipeline.runner import run_pipeline


class AnalyzeView(APIView):
    def post(self, request):
        url = request.data.get("tiktok_url")

        if not url:
            return Response(
                {"error": "tiktok_url is required"},
                status=status.HTTP_400_BAD_REQUEST
            )

        job_id = create_job()
        run_pipeline(job_id, url)

        return Response(
            {"job_id": job_id, "status": "processing"},
            status=status.HTTP_202_ACCEPTED
        )


class StatusView(APIView):
    def post(self, request):
        job_id = request.data.get("job_id")

        if not job_id:
            return Response(
                {"error": "job_id is required"},
                status=status.HTTP_400_BAD_REQUEST
            )

        job = JOB_STORE.get(job_id)

        if not job:
            return Response(
                {"error": "job not found"},
                status=status.HTTP_404_NOT_FOUND
            )

        return Response(job, status=status.HTTP_200_OK)
