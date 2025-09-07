from django.db import models


class Empresa(models.Model):
    nome = models.CharField(max_length=255)
    cnpj = models.CharField(max_length=20, unique=True)
    criado_em = models.DateTimeField(auto_now_add=True)
    atualizado_em = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.nome


class Equipe(models.Model):
    nome = models.CharField(max_length=255)
    empresa = models.ForeignKey(Empresa, on_delete=models.CASCADE, related_name="equipes")
    criado_em = models.DateTimeField(auto_now_add=True)
    atualizado_em = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.nome} ({self.empresa.nome})"


class Pessoa(models.Model):
    nome = models.CharField(max_length=255)
    email = models.EmailField(unique=True)
    equipe = models.ForeignKey(Equipe, on_delete=models.CASCADE, related_name="pessoas")
    criado_em = models.DateTimeField(auto_now_add=True)
    atualizado_em = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.nome} ({self.email})"


class Pergunta(models.Model):
    TIPO_LIKERT_5 = "likert5"      # Escala de 1 a 5
    TIPO_TEXTO = "texto"           # Resposta aberta
    TIPO_MULTIPLA = "multipla"     # Múltipla escolha

    TIPOS = [
        (TIPO_LIKERT_5, "Likert 1-5"),
        (TIPO_TEXTO, "Texto"),
        (TIPO_MULTIPLA, "Múltipla escolha"),
    ]

    texto = models.CharField(max_length=255)
    tipo = models.CharField(max_length=20, choices=TIPOS, default=TIPO_LIKERT_5)
    ativa = models.BooleanField(default=True)
    opcoes = models.TextField(blank=True, default="")  # uma opção por linha (se múltipla escolha)

    def __str__(self):
        return self.texto


class Pesquisa(models.Model):
    titulo = models.CharField(max_length=120)
    descricao = models.TextField(blank=True, default="")
    equipes_alvo = models.ManyToManyField(Equipe, related_name="pesquisas")
    perguntas = models.ManyToManyField(Pergunta, related_name="pesquisas")

    inicio = models.DateTimeField(null=True, blank=True)
    fim = models.DateTimeField(null=True, blank=True)
    ativa = models.BooleanField(default=True)

    criado_em = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.titulo


class Resposta(models.Model):
    pesquisa = models.ForeignKey(Pesquisa, on_delete=models.CASCADE, related_name="respostas")
    pessoa = models.ForeignKey(Pessoa, on_delete=models.CASCADE, related_name="respostas")
    pergunta = models.ForeignKey(Pergunta, on_delete=models.CASCADE, related_name="respostas")
    valor = models.TextField()  # pode ser número (likert), texto ou opção escolhida
    criado_em = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ("pesquisa", "pessoa", "pergunta")

    def __str__(self):
        return f"{self.pessoa.nome} -> {self.pergunta.texto} ({self.pesquisa.titulo})"
