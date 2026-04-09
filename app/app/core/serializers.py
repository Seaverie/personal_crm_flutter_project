from rest_framework import serializers
from django.contrib.auth import get_user_model
from .models import Contact, Interaction

User = get_user_model()

class RegisterSerializer(serializers.ModelSerializer):
    password = serializers.CharField(
        write_only=True,
        required=True,
        style={'input_type': 'password'},
        min_length=8
    )
    password_confirm = serializers.CharField(
        write_only=True,
        required=True,
        style={'input_type': 'password'}
    )

    class Meta:
        model = User
        fields = ('id', 'email', 'full_name', 'password', 'password_confirm')

    def validate(self, data):
        if data['password'] != data['password_confirm']:
            raise serializers.ValidationError({"password": "Passwords do not match."})
        return data

    def create(self, validated_data):
        user = User.objects.create_user(
            email=validated_data['email'],
            password=validated_data['password'],
            full_name=validated_data['full_name']
        )
        return user

class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ('id', 'email', 'full_name', 'avatar_url', 'created_at')
        read_only_fields = ('id', 'email', 'created_at')


class ContactSerializer(serializers.ModelSerializer):

    class Meta:
        model = Contact
        fields = '__all__'
        read_only_fields = ('id', 'user', 'created_at', 'updated_at')

    def get_interaction_count(self, obj):
        return obj.interactions.count()


class ContactListSerializer(serializers.ModelSerializer):
    class Meta:
        model = Contact
        fields = ('id', 'name', 'phone', 'email', 'is_favorite', 'avatar_url')
        read_only_fields = ('id',)


class InteractionSerializer(serializers.ModelSerializer):
    contact_name = serializers.CharField(source='contact.name', read_only=True)

    class Meta:
        model = Interaction
        fields = '__all__'
        read_only_fields = ('id', 'created_at', 'updated_at')

    def validate_interaction_date(self, value):
        from django.utils import timezone
        if value > timezone.now():
            raise serializers.ValidationError("Interaction date cannot be in the future.")
        return value