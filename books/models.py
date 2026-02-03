from django.db import models


class Book(models.Model):
    book_id = models.CharField(max_length=50, primary_key=True)
    title = models.CharField(max_length=500)
    author = models.CharField(max_length=300)
    year = models.IntegerField(null=True, blank=True)
    genres = models.CharField(max_length=300, blank=True)
    description = models.TextField(blank=True)
    cover_url = models.URLField(max_length=500, blank=True)
    
    def __str__(self):
        return f"{self.title} by {self.author}"
    
    class Meta:
        ordering = ['title']


class Rating(models.Model):
    user_id = models.IntegerField(db_index=True)
    book = models.ForeignKey(Book, on_delete=models.CASCADE, related_name='ratings')
    rating = models.FloatField()
    created = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        unique_together = ('user_id', 'book')
        ordering = ['-created']
    
    def __str__(self):
        return f"User {self.user_id} rated {self.book.title}: {self.rating}"


class Similarity(models.Model):
    source = models.CharField(max_length=50, db_index=True)
    target = models.CharField(max_length=50, db_index=True)
    similarity = models.FloatField()
    
    class Meta:
        unique_together = ('source', 'target')
        ordering = ['-similarity']
    
    def __str__(self):
        return f"{self.source} -> {self.target}: {self.similarity:.3f}"
