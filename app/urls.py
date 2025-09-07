from django.urls import path, include
from rest_framework.routers import DefaultRouter

from .views import PerguntaViewSet, PesquisaViewSet, RespostaViewSet

router = DefaultRouter()
router.register(r"perguntas", PerguntaViewSet, basename="perguntas")
router.register(r"pesquisas", PesquisaViewSet, basename="pesquisas")
router.register(r"respostas", RespostaViewSet, basename="respostas")

urlpatterns = [
    path("", include(router.urls)),
]
