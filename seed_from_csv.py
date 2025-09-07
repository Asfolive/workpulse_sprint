# seed_from_csv.py
# Uso: python seed_from_csv.py
# Coloque este script na mesma pasta do manage.py e também os arquivos:
# - empresas.csv
# - equipes.csv
# - pessoas.csv (opcional, se existir o modelo Pessoa)

import os
import sys
import csv
from pathlib import Path

# ----------------- Bootstrap do Django (autodetect) -----------------
def autodetect_settings_module():
    """
    Tenta deduzir DJANGO_SETTINGS_MODULE procurando por uma pasta com settings.py
    ao lado do manage.py. Retorna algo como 'meuprojeto.settings'.
    """
    cwd = Path(__file__).resolve().parent
    candidates = []
    for p in cwd.iterdir():
        if p.is_dir() and (p / "settings.py").exists():
            if not (p / "__init__.py").exists():
                try:
                    (p / "__init__.py").touch(exist_ok=True)
                except Exception:
                    pass
            candidates.append(p.name)
    if len(candidates) == 1:
        return f"{candidates[0]}.settings"
    for fav in ("config", "core", "project", "projeto"):
        if fav in candidates:
            return f"{fav}.settings"
    if candidates:
        return f"{candidates[0]}.settings"
    return None

HERE = Path(__file__).resolve().parent
if not (HERE / "manage.py").exists():
    print("❌ Coloque este script na mesma pasta do manage.py antes de rodar.")
    sys.exit(1)

if "DJANGO_SETTINGS_MODULE" not in os.environ:
    guessed = autodetect_settings_module()
    if not guessed:
        print("❌ Não foi possível detectar o módulo de settings.")
        sys.exit(1)
    os.environ["DJANGO_SETTINGS_MODULE"] = guessed
    print(f"🔧 DJANGO_SETTINGS_MODULE = {guessed}")

sys.path.insert(0, str(HERE))

import django
django.setup()

# ----------------- Imports Django após setup -----------------
from django.db import transaction
from django.apps import apps
from django.core.exceptions import ObjectDoesNotExist

# ----------------- Utilidades -----------------
def read_csv(path):
    """
    Tenta abrir CSV em utf-8, se falhar tenta utf-8-sig, se falhar latin1.
    """
    for enc in ("utf-8", "utf-8-sig", "latin1"):
        try:
            with open(path, newline='', encoding=enc) as f:
                return list(csv.DictReader(f))
        except UnicodeDecodeError:
            continue
        except FileNotFoundError:
            raise
    raise UnicodeDecodeError("Nenhum encoding funcionou para abrir " + path)

def get_model_by_name(object_name):
    for model in apps.get_models():
        if model._meta.object_name.lower() == object_name.lower():
            return model
    raise LookupError(f'Model "{object_name}" não encontrado nos apps instalados.')

def get_fk_field_name(model, related_model):
    for f in model._meta.get_fields():
        if getattr(f, "many_to_one", False) and getattr(f, "related_model", None) == related_model:
            return f.name
    return related_model._meta.model_name

def has_field(model, field_name):
    return field_name in {f.name for f in model._meta.get_fields()}

# ----------------- Resolve modelos -----------------
Empresa = get_model_by_name("Empresa")
Equipe  = get_model_by_name("Equipe")
try:
    Pessoa = get_model_by_name("Pessoa")
    HAS_PESSOA = True
except LookupError:
    Pessoa = None
    HAS_PESSOA = False

EQUIPE_EMPRESA_FK = get_fk_field_name(Equipe, Empresa)
PESSOA_EQUIPE_FK  = get_fk_field_name(Pessoa, Equipe) if HAS_PESSOA else None

# ----------------- Exec principal -----------------
@transaction.atomic
def run():
    # 1) EMPRESAS -------------------------------------------------------------
    try:
        empresas = read_csv('empresas.csv')
        print('🔎 Lendo empresas.csv...')
    except FileNotFoundError:
        empresas = []
        print('⚠️  empresas.csv não encontrado — pulando.')
    for row in empresas:
        nome = (row.get('nome') or '').strip()
        cnpj = (row.get('cnpj') or '').strip() or None
        if not nome:
            continue
        obj, created = Empresa.objects.update_or_create(
            nome=nome,
            defaults={'cnpj': cnpj} if has_field(Empresa, 'cnpj') else {}
        )
        print(('[EMPRESA][NEW] ' if created else '[EMPRESA][UPD] ') + f'{obj.id} - {obj}')

    # 2) EQUIPES --------------------------------------------------------------
    try:
        equipes = read_csv('equipes.csv')
        print('🔎 Lendo equipes.csv...')
    except FileNotFoundError:
        equipes = []
        print('⚠️  equipes.csv não encontrado — pulando.')
    for row in equipes:
        nome = (row.get('nome') or '').strip()
        empresa_nome = (row.get('empresa_nome') or '').strip()
        if not (nome and empresa_nome):
            continue
        try:
            empresa = Empresa.objects.get(nome=empresa_nome)
        except ObjectDoesNotExist:
            raise RuntimeError(f'Empresa "{empresa_nome}" não encontrada (equipes.csv).')
        lookup = {'nome': nome, EQUIPE_EMPRESA_FK: empresa}
        obj, created = Equipe.objects.update_or_create(
            **lookup,
            defaults={}
        )
        print(('[EQUIPE][NEW] ' if created else '[EQUIPE][OK ] ') + f'{obj.id} - {obj} (empresa={empresa})')

    # 3) PESSOAS --------------------------------------------------------------
    if HAS_PESSOA:
        try:
            pessoas = read_csv('pessoas.csv')
            print('🔎 Lendo pessoas.csv...')
        except FileNotFoundError:
            pessoas = []
            print('⚠️  pessoas.csv não encontrado — pulando.')
        for row in pessoas:
            nome   = (row.get('nome') or '').strip()
            email  = (row.get('email') or '').strip().lower()
            eqnome = (row.get('equipe_nome') or '').strip()
            if not (nome and eqnome):
                continue
            try:
                equipe = Equipe.objects.get(nome=eqnome)
            except ObjectDoesNotExist:
                raise RuntimeError(f'Equipe "{eqnome}" não encontrada (pessoas.csv).')

            if email and has_field(Pessoa, 'email'):
                lookup = {'email': email}
                defaults = {PESSOA_EQUIPE_FK: equipe}
                if has_field(Pessoa, 'nome'):
                    defaults['nome'] = nome
            else:
                lookup = {'nome': nome, PESSOA_EQUIPE_FK: equipe}
                defaults = {}
                if email and has_field(Pessoa, 'email'):
                    defaults['email'] = email

            obj, created = Pessoa.objects.update_or_create(**lookup, defaults=defaults)
            print(('[PESSOA][NEW] ' if created else '[PESSOA][OK ] ') + f'{obj.id} - {obj} (equipe={equipe})')

    print('✅ Seed finalizado com sucesso.')

if __name__ == "__main__":
    run()
