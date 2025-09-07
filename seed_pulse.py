# seed_pulse.py
# Uso: python seed_pulse.py
# Cria Perguntas, uma Pesquisa e Respostas de exemplo usando os modelos do app "app".

import os
import sys
from pathlib import Path
import random

# -------- Bootstrap Django (usa DJANGO_SETTINGS_MODULE do projeto) --------
HERE = Path(__file__).resolve().parent
if "DJANGO_SETTINGS_MODULE" not in os.environ:
    # Ajuste se seu settings tiver outro nome/pasta
    os.environ["DJANGO_SETTINGS_MODULE"] = "workpulse_conf_django.settings"

sys.path.insert(0, str(HERE))

import django
django.setup()

from django.db import transaction
from django.apps import apps

# Descobre modelos do app "app"
Empresa = apps.get_model("app", "Empresa")
Equipe = apps.get_model("app", "Equipe")
Pessoa = apps.get_model("app", "Pessoa")
Pergunta = apps.get_model("app", "Pergunta")
Pesquisa = apps.get_model("app", "Pesquisa")
Resposta = apps.get_model("app", "Resposta")


@transaction.atomic
def run():
    # --- 1) Garantir que existem equipes e pessoas ---
    if Equipe.objects.count() == 0 or Pessoa.objects.count() == 0:
        print("❌ Não há equipes/pessoas. Rode primeiro: python seed_from_csv.py")
        return

    # --- 2) Criar Perguntas (idempotente) ---
    perguntas_defs = [
        {"texto": "Como está seu nível de energia hoje?", "tipo": "likert5", "ativa": True, "opcoes": ""},
        {"texto": "Quão satisfeito(a) você está com sua carga de trabalho?", "tipo": "likert5", "ativa": True, "opcoes": ""},
        {"texto": "Qual melhoria teria maior impacto no seu dia a dia?", "tipo": "texto", "ativa": True, "opcoes": ""},
    ]
    perguntas_objs = []
    for pd in perguntas_defs:
        obj, _ = Pergunta.objects.get_or_create(
            texto=pd["texto"],
            defaults={"tipo": pd["tipo"], "ativa": pd["ativa"], "opcoes": pd["opcoes"]},
        )
        perguntas_objs.append(obj)
    print(f"📝 Perguntas ativas: {Pergunta.objects.count()}")

    # --- 3) Criar Pesquisa (usa 2 primeiras equipes + todas as perguntas) ---
    equipes_alvo = list(Equipe.objects.order_by("id")[:2])
    if not equipes_alvo:
        print("❌ Não há equipes para vincular na pesquisa.")
        return

    pesquisa, created = Pesquisa.objects.get_or_create(
        titulo="Pulse de Demonstração",
        defaults={
            "descricao": "Check-in rápido para o vídeo do TCC",
            "ativa": True,
        },
    )
    pesquisa.equipes_alvo.set(equipes_alvo)
    pesquisa.perguntas.set(perguntas_objs)
    pesquisa.save()
    print(f"📊 Pesquisa: {pesquisa.titulo} (equipes alvo={len(equipes_alvo)}, perguntas={len(perguntas_objs)})")

    # --- 4) Gerar respostas para as 10 primeiras pessoas das equipes alvo ---
    pessoas_alvo = list(Pessoa.objects.filter(equipe__in=equipes_alvo).order_by("id")[:10])
    total = 0
    for pessoa in pessoas_alvo:
        for pergunta in perguntas_objs:
            if pergunta.tipo == "likert5":
                valor = str(random.randint(3, 5))  # respostas positivas para a demo
            else:
                valor = "Foco em comunicação e priorização."
            # Evita duplicar se rodar mais de uma vez
            Resposta.objects.get_or_create(
                pesquisa=pesquisa,
                pessoa=pessoa,
                pergunta=pergunta,
                defaults={"valor": valor},
            )
            total += 1

    print(f"✅ Respostas criadas/garantidas: {total}")
    print("🎉 Pronto! Teste no DRF UI: /api/perguntas/, /api/pesquisas/, /api/respostas/")


if __name__ == "__main__":
    run()
