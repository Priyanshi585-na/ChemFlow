import pandas as pd
from .models import EquipmentsCsv,Analysis
from .utils import compute_stats, compute_type_stats
from rest_framework.decorators import api_view, permission_classes
from rest_framework.response import Response
from rest_framework import status
from .serializers import AnalysisSerializer
from .pdf_utils import generate_summary_pdf
from django.shortcuts import get_object_or_404
from django.http import FileResponse
from rest_framework.permissions import IsAuthenticated


@api_view(["POST"])
@permission_classes([IsAuthenticated])
def upload_csv_api(request):
       
        csv_file = request.FILES.get('csv_file')

        if not csv_file:
            return Response({"error": " Upload the file"},status=status.HTTP_400_BAD_REQUEST)
        
        if not csv_file.name.endswith('.csv'):
            return Response({"error": "Only CSV file supported"},status= status.HTTP_400_BAD_REQUEST)

        csv_obj = EquipmentsCsv.objects.create(csv_file = csv_file)

        df = pd.read_csv(csv_obj.csv_file.path)
        df = df.apply(pd.to_numeric, errors = 'ignore')

        stats = {}
        num_cols = df.select_dtypes(include = 'number').columns
        for col in num_cols:
            s = compute_stats(df, col)
            stats[col] = s

        type_stats =compute_type_stats(df)
        Analysis.objects.create(csv_file = csv_obj, row_count = len(df), stats = stats ,type_stats = type_stats )

        old_csvs = EquipmentsCsv.objects.order_by('-uploaded_at')
        for old in old_csvs[5:]:
            old.csv_file.delete()
            old.delete()
        

        return Response({"success" : "CSV Uploaded successfully!"}, status=status.HTTP_201_CREATED)
    


@api_view(["GET"])
@permission_classes([IsAuthenticated])
def analysis_history_api(request):
     analyses = Analysis.objects.select_related("csv_file").order_by("-created_at")[:5]   
     serializer = AnalysisSerializer(analyses, many = True)
     return Response(serializer.data)



@api_view(["GET"])
@permission_classes([IsAuthenticated])
def download_summary_pdf_view(request, analysis_id):
     analysis = get_object_or_404(Analysis, id = analysis_id)
     pdf_buffer = generate_summary_pdf(analysis)

     return FileResponse(pdf_buffer, as_attachment=True, filename=f"summary_{analysis_id}.pdf", content_type = "application/pdf")


