from rest_framework import viewsets, generics, status, permissions
from rest_framework.response import Response
from django.contrib.auth import get_user_model

from .models import Contact, Interaction
from .serializers import (
    RegisterSerializer,
    UserSerializer,
    ContactSerializer,
    InteractionSerializer,
)

User = get_user_model()

class RegisterView(generics.CreateAPIView):
    queryset = User.objects.all()
    serializer_class = RegisterSerializer
    permission_classes = [permissions.AllowAny]


class UserProfileView(generics.RetrieveUpdateAPIView):
    serializer_class = UserSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_object(self):
        return self.request.user


class ContactViewSet(viewsets.ModelViewSet):
    serializer_class = ContactSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return Contact.objects.filter(user=self.request.user)

    def perform_create(self, serializer):
        """Auto-set the user field when creating a contact."""
        serializer.save(user=self.request.user)


# ==========================================
# 3. INTERACTION VIEWSET (Simplified)
# ==========================================

class InteractionViewSet(viewsets.ModelViewSet):
    serializer_class = InteractionSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        queryset = Interaction.objects.filter(contact__user=self.request.user)

        contact_id = self.request.query_params.get('contact')
        if contact_id:
            queryset = queryset.filter(contact_id=contact_id)

        return queryset