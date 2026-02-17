from django.db import models

class Book(models.Model):
    title = models.CharField(max_length=200)
    author = models.CharField(max_length=200)
    total_pages = models.IntegerField()
    current_page = models.IntegerField()
    summary = models.TextField()
    reminder_date = models.DateTimeField()
    image = models.ImageField(upload_to='book_images/', null=True, blank=True)

    def __str__(self):
        return self.title

    def progress(self):
        if self.total_pages == 0:
            return 0
        return int((self.current_page / self.total_pages) * 100)
