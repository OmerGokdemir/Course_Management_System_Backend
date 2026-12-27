from rest_framework import generics
from students.api.permissions import IsStaffOrReadOnly
from students.models import Teacher, Course, Student
from students.api.serializers import TeacherSerializer, CourseSerializer, StudentSerializer

class TeacherListCreateAPIView(generics.ListCreateAPIView):
    queryset = Teacher.objects.all().order_by("id")
    serializer_class = TeacherSerializer
    permission_classes = [IsStaffOrReadOnly]
    
class TeacherDetailAPIView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Teacher.objects.all().order_by("id")
    serializer_class = TeacherSerializer
    permission_classes = [IsStaffOrReadOnly]
    
    
class CourseListCreateAPIView(generics.ListCreateAPIView):
    queryset = Course.objects.all().order_by("id")
    serializer_class = CourseSerializer
    permission_classes = [IsStaffOrReadOnly]
    
class CourseDetailAPIView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Course.objects.all().order_by("id")
    serializer_class = CourseSerializer
    permission_classes = [IsStaffOrReadOnly]
    
    
class OwnStudentQuerysetMixin:
    """Staff see every student, other users see only their own record."""

    queryset = Student.objects.all().order_by("id")

    def get_queryset(self):
        queryset = super().get_queryset()
        if self.request.user.is_staff:
            return queryset
        return queryset.filter(user_id=self.request.user.id)


class StudentListCreateAPIView(OwnStudentQuerysetMixin, generics.ListCreateAPIView):
    serializer_class = StudentSerializer
    permission_classes = [IsStaffOrReadOnly]
    
class StudentDetailAPIView(OwnStudentQuerysetMixin, generics.RetrieveUpdateDestroyAPIView):
    serializer_class = StudentSerializer
    permission_classes = [IsStaffOrReadOnly]
