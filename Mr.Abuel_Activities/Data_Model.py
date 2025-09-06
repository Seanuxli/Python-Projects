from datetime import datetime

class Student:
    def __init__(self, name, email=None):
        self.name = name
        self.email = email

class Course:
    def __init__(self, code, title):
        self.code = code
        self.title = title

class Enroll:
    def __init__(self, course, title, description, requested_by):
        self.course = course
        self.title = title
        self.description = description
        self.requested_by = requested_by
        self.created_at = datetime.now()
        self.attendees = []
        self.documents = []

    def add_attendee(self, student):
        self.attendees.append(student)

    def add_document(self, link):
        self.documents.append(link)

    def show_info(self):
        print(f"Enrollment Title: {self.title}")
        print(f"Course: {self.course.title} ({self.course.code})")
        print(f"Requested by: {self.requested_by.name}")
        print(f"Description: {self.description}")
        print(f"Created at: {self.created_at}")
        print(f"Attendees: {[s.name for s in self.attendees]}")
        print(f"Documents: {self.documents}")


student1 = Student("Sean Alexander Abad", "xander8996@gmail.com")
course1 = Course("CS201", "Computer Science")

enrollment = Enroll(
    course=course1,
    title="Course Enrollment Batch 1",
    description="Enrollment for first semester students.",
    requested_by=student1
)

enrollment.add_attendee(Student("EJ Ricalde"))
enrollment.add_attendee(Student("Vonbryan Banal"))
enrollment.add_attendee(Student("Cristian Lee"))
enrollment.add_document("https://example.com/document1.pdf")

enrollment.show_info()