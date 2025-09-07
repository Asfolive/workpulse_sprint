from django.contrib import admin
from .models import Empresa, Equipe, Pessoa, Pergunta, Pesquisa, Resposta


@admin.register(Empresa)
class EmpresaAdmin(admin.ModelAdmin):
    list_display = ("id", "nome", "cnpj", "criado_em", "atualizado_em")
    search_fields = ("nome", "cnpj")
    ordering = ("id",)


@admin.register(Equipe)
class EquipeAdmin(admin.ModelAdmin):
    list_display = ("id", "nome", "empresa", "criado_em", "atualizado_em")
    list_filter = ("empresa",)
    search_fields = ("nome", "empresa__nome")
    ordering = ("id",)


@admin.register(Pessoa)
class PessoaAdmin(admin.ModelAdmin):
    list_display = ("id", "nome", "email", "equipe", "criado_em", "atualizado_em")
    list_filter = ("equipe",)
    search_fields = ("nome", "email", "equipe__nome", "equipe__empresa__nome")
    ordering = ("id",)


@admin.register(Pergunta)
class PerguntaAdmin(admin.ModelAdmin):
    list_display = ("id", "texto", "tipo", "ativa")
    list_filter = ("tipo", "ativa")
    search_fields = ("texto",)
    ordering = ("id",)


@admin.register(Pesquisa)
class PesquisaAdmin(admin.ModelAdmin):
    list_display = ("id", "titulo", "ativa", "inicio", "fim", "criado_em")
    list_filter = ("ativa",)
    search_fields = ("titulo", "descricao")
    filter_horizontal = ("equipes_alvo", "perguntas")
    ordering = ("id",)


@admin.register(Resposta)
class RespostaAdmin(admin.ModelAdmin):
    list_display = ("id", "pesquisa", "pessoa", "pergunta", "valor", "criado_em")
    list_filter = ("pesquisa", "pergunta")
    search_fields = (
        "valor",
        "pessoa__nome",
        "pessoa__email",
        "pergunta__texto",
        "pesquisa__titulo",
    )
    ordering = ("-id",)
