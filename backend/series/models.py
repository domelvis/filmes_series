from django.db import models

class Series(models.Model):
    title = models.CharField('Título', max_length=200)
    description = models.TextField('Descrição')
    genre = models.CharField('Gênero', max_length=100)
    release_date = models.DateField('Data de Lançamento')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = 'Série'
        verbose_name_plural = 'Séries'

    def __str__(self):
        return self.title

class Season(models.Model):
    series = models.ForeignKey(Series, on_delete=models.CASCADE, related_name='seasons')
    season_number = models.IntegerField('Número da Temporada')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = 'Temporada'
        verbose_name_plural = 'Temporadas'
        unique_together = ['series', 'season_number']

    def __str__(self):
        return f'{self.series.title} - Temporada {self.season_number}'

class Episode(models.Model):
    season = models.ForeignKey(Season, on_delete=models.CASCADE, related_name='episodes')
    episode_number = models.IntegerField('Número do Episódio')
    title = models.CharField('Título', max_length=200)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = 'Episódio'
        verbose_name_plural = 'Episódios'
        unique_together = ['season', 'episode_number']

    def __str__(self):
        return f'{self.season.series.title} - T{self.season.season_number}E{self.episode_number} - {self.title}'
