from django.db import models

class Task(models.Model):
    title = models.CharField(verbose_name="Título",max_length=200, null=False, blank=False)
    create_task = models.DateField(auto_now_add=True, null=False, blank=False)
    dead_line = models.DateField(verbose_name="Data de entrega",null=False,blank=False)
    finished_task = models.DateField(null=True, blank=True)

    class Meta:
        ordering = ["dead_line"]


    def __str__(self):
        return self.title
