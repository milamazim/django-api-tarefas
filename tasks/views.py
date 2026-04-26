from rest_framework import viewsets
from rest_framework.response import Response
from rest_framework.decorators import api_view
from .models import Task
from .serializers import TaskSerializer

class TaskViewSet(viewsets.ModelViewSet):
    queryset = Task.objects.all()
    serializer_class = TaskSerializer

@api_view(['GET'])
def stats(request):
    total = Task.objects.count()
    concluidas = Task.objects.filter(concluido=True).count()
    pendentes = Task.objects.filter(concluido=False).count()
    
    if total > 0:
        percentual = (concluidas / total) * 100
    else:
        percentual = 0
    
    return Response({
        "total": total,
        "concluidas": concluidas,
        "pendentes": pendentes,
        "percentual_concluido": percentual
    })

    