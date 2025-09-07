from rest_framework import viewsets
from rest_framework.permissions import AllowAny  # troque para IsAuthenticated se precisar
from rest_framework.decorators import action
from rest_framework.response import Response

from .models import Pergunta, Pesquisa, Resposta, Pessoa
from .serializers import (
    PerguntaSerializer,
    PesquisaSerializer,
    RespostaSerializer,
)


class PerguntaViewSet(viewsets.ModelViewSet):
    queryset = Pergunta.objects.all().order_by("-id")
    serializer_class = PerguntaSerializer
    permission_classes = [AllowAny]


class PesquisaViewSet(viewsets.ModelViewSet):
    queryset = Pesquisa.objects.all().order_by("-id")
    serializer_class = PesquisaSerializer
    permission_classes = [AllowAny]

    @action(detail=True, methods=["get"], url_path="alvo-pessoas")
    def alvo_pessoas(self, request, pk=None):
        """Lista rápida das pessoas que pertencem às equipes-alvo da pesquisa."""
        pesquisa = self.get_object()
        pessoas = (
            Pessoa.objects.filter(equipe__in=pesquisa.equipes_alvo.all())
            .values("id", "nome", "email", "equipe_id")
            .order_by("id")
        )
        return Response(list(pessoas))


class RespostaViewSet(viewsets.ModelViewSet):
    queryset = Resposta.objects.select_related("pesquisa", "pessoa", "pergunta").order_by("-id")
    serializer_class = RespostaSerializer
    permission_classes = [AllowAny]
