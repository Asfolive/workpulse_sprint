from rest_framework import serializers
from .models import Empresa, Equipe, Pessoa, Pergunta, Pesquisa, Resposta


# --- (opcional) serializers básicos já que você tem esses modelos ---
class EmpresaSerializer(serializers.ModelSerializer):
    class Meta:
        model = Empresa
        fields = ["id", "nome", "cnpj", "criado_em", "atualizado_em"]


class EquipeSerializer(serializers.ModelSerializer):
    class Meta:
        model = Equipe
        fields = ["id", "nome", "empresa", "criado_em", "atualizado_em"]


class PessoaSerializer(serializers.ModelSerializer):
    class Meta:
        model = Pessoa
        fields = ["id", "nome", "email", "equipe", "criado_em", "atualizado_em"]


# --- NOVOS ---
class PerguntaSerializer(serializers.ModelSerializer):
    class Meta:
        model = Pergunta
        fields = ["id", "texto", "tipo", "ativa", "opcoes"]


class PesquisaSerializer(serializers.ModelSerializer):
    equipes_alvo = serializers.PrimaryKeyRelatedField(
        many=True, queryset=Equipe.objects.all()
    )
    perguntas = serializers.PrimaryKeyRelatedField(
        many=True, queryset=Pergunta.objects.all()
    )

    class Meta:
        model = Pesquisa
        fields = [
            "id",
            "titulo",
            "descricao",
            "equipes_alvo",
            "perguntas",
            "inicio",
            "fim",
            "ativa",
            "criado_em",
        ]
        read_only_fields = ["criado_em"]


class RespostaSerializer(serializers.ModelSerializer):
    class Meta:
        model = Resposta
        fields = ["id", "pesquisa", "pessoa", "pergunta", "valor", "criado_em"]
        read_only_fields = ["criado_em"]

    def validate(self, attrs):
        pesquisa = attrs.get("pesquisa")
        pessoa = attrs.get("pessoa")
        pergunta = attrs.get("pergunta")

        # Pessoa precisa estar em uma das equipes alvo da pesquisa
        if pesquisa and pessoa:
            equipe = getattr(pessoa, "equipe", None)
            if equipe and not pesquisa.equipes_alvo.filter(pk=equipe.pk).exists():
                raise serializers.ValidationError(
                    "Pessoa não pertence às equipes-alvo desta pesquisa."
                )

        # Pergunta precisa pertencer à pesquisa
        if pesquisa and pergunta:
            if not pesquisa.perguntas.filter(pk=pergunta.pk).exists():
                raise serializers.ValidationError(
                    "Pergunta não faz parte desta pesquisa."
                )

        return attrs
