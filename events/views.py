
from django.db.models import Q, F, Count
from rest_framework import generics
from .models import Event
from .serializers import EventSerializer


class EventListCreateView(generics.ListCreateAPIView):
    serializer_class = EventSerializer

    def get_queryset(self):
        queryset = (
            Event.objects
            .select_related('category', 'organizer')
            .prefetch_related('attendees')
            .annotate(attendee_count=Count('attendees'))
            .filter(is_active=True)
        )

        # Events with price below $50 OR web-dev category
        if self.request.query_params.get('special') == 'true':
            queryset = queryset.filter(
                Q(price__lt=50) |
                Q(category__slug='web-dev')
            )

        # Events where registered attendees exceed capacity
        if self.request.query_params.get('over_capacity') == 'true':
            queryset = queryset.filter(
                attendee_count__gt=F('max_capacity')
            )

        return queryset


class EventDetailView(generics.RetrieveUpdateDestroyAPIView):
    serializer_class = EventSerializer
    queryset = (
        Event.objects
        .select_related('category', 'organizer')
        .prefetch_related('attendees')
    )
