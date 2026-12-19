from django.db import models

class EventQuerySet(models.QuerySet):
    # TODO: Add a method that returns active events with category and organizer
    # loaded efficiently. Consider select_related().
    pass
