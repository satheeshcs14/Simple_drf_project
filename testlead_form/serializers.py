from rest_framework import serializers
from testlead_form.models import StudentForm

# class StudentFormSerializer(serializers.ModelSerializer):
#     class Meta:
#         model = StudentForm
#         fields = ['id', 'name', 'gender', 'college', 'batch', 'degree', 'grade']
#         exclude = ['user']
#         # read_only_fields = ['user']   ✅ user is shown but not accepted from frontend

#         # notice we are not including 'user' here
#         # because it will be automatically taken from the logged-in user

#     def create(self, validated_data):
#         user = self.context['request'].user
#         # automatically attach the logged-in user
#         student_form = StudentForm.objects.create(user=user, **validated_data)
#         return "form submit succesfully"
class StudentFormSerializer(serializers.ModelSerializer):
    class Meta:
        model = StudentForm
        fields = ['id', 'user', 'name', 'gender', 'college', 'batch', 'degree', 'grade']
        read_only_fields = ['user']  # ✅ user is shown but not accepted from frontend

    def create(self, validated_data):
        validated_data['user'] = self.context['request'].user
        return super().create(validated_data)
