from django.db import models
import uuid_extensions


class BaseModel(models.Model):
    """
    An abstract base model that provides common fields for all models in the application.
    """
    id = models.UUIDField(primary_key=True, default=uuid_extensions.uuid7, editable=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        abstract = True
        ordering = ('-created_at',)
