# internships/serializers.py
from django.contrib.auth import get_user_model
from rest_framework import serializers

from .models import InternshipRequest


class StudentSerializer(serializers.ModelSerializer):
    """Challenge A: nested student representation (username, email, role)."""

    class Meta:
        model = get_user_model()
        fields = ['id', 'username', 'email', 'role']


class InternshipRequestSerializer(serializers.ModelSerializer):
    # Challenge A: render the nested student object instead of a raw ID.
    # The student is taken from request.user in the view (perform_create),
    # so it is read-only here and clients only send the internship fields.
    student = StudentSerializer(read_only=True)
    student_username = serializers.ReadOnlyField(source='student.username')

    class Meta:
        model = InternshipRequest
        fields = ['id', 'student', 'student_username', 'company_name', 'position',
                  'start_date', 'end_date', 'status', 'created_at']
        read_only_fields = ['id', 'status', 'created_at']

    def validate(self, attrs):
        """Challenge C: start_date must be strictly earlier than end_date."""
        start = attrs.get('start_date', getattr(self.instance, 'start_date', None))
        end = attrs.get('end_date', getattr(self.instance, 'end_date', None))
        if start and end and start >= end:
            raise serializers.ValidationError(
                {'end_date': 'end_date must be later than start_date.'}
            )
        return attrs
