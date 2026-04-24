from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticatedOrReadOnly
from.models import Message
from.serializers import MessageSerializer
from.permissions import IsSenderOrReadOnly


class MessageViewSet(viewsets.ModelViewSet):
    queryset = Message.objects.all()
    serializer_class = MessageSerializer

    permission_classes = [IsAuthenticatedOrReadOnly,  IsSenderOrReadOnly]

    def perform_create(self, serializer):
        # Mesajı yaradan şəxs avtomatik 'sender' olur
        serializer.save(sender=self.request.user)