from datetime import datetime
from decimal import Decimal

from sqlalchemy import (
    String,
    DateTime,
    Boolean,
    Text,
    Integer,
    Numeric,
    ForeignKey,
    UniqueConstraint,
    CheckConstraint,
    func,
)

from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database.connection import Base


# ==========================================
# 1. USER MODEL
# ==========================================

class User(Base):
    __tablename__ = "users"

    __table_args__ = (
        CheckConstraint(
            "role IN ('admin', 'instructor', 'student')",
            name="ck_users_role"
        ),
    )

    id: Mapped[int] = mapped_column(primary_key=True)

    full_name: Mapped[str] = mapped_column(
        String, nullable=False
    )

    email: Mapped[str] = mapped_column(
        String, unique=True, nullable=False
    )

    hashed_password: Mapped[str] = mapped_column(
        String, nullable=False
    )

    role: Mapped[str] = mapped_column(
        String, nullable=False
    )

    is_active: Mapped[bool] = mapped_column(
        Boolean, default=True, nullable=False
    )

    created_at: Mapped[datetime] = mapped_column(
        DateTime, server_default=func.now()
    )

    # Relationships
    enrollments: Mapped[list["Enrollment"]] = relationship(
        back_populates="student"
    )

    progress_records: Mapped[list["Progress"]] = relationship(
        back_populates="student"
    )


# ==========================================
# 2. COURSE MODEL
# ==========================================

class Course(Base):
    __tablename__ = "courses"

    id: Mapped[int] = mapped_column(primary_key=True)

    title: Mapped[str] = mapped_column(
        String, nullable=False
    )

    description: Mapped[str] = mapped_column(
        Text, nullable=False
    )

    duration: Mapped[int] = mapped_column(
        Integer, nullable=False
    )

    price: Mapped[Decimal] = mapped_column(
        Numeric(10, 2), nullable=False
    )

    is_active: Mapped[bool] = mapped_column(
        Boolean, default=True, nullable=False
    )

    # Relationships
    lessons: Mapped[list["Lesson"]] = relationship(
        back_populates="course"
    )

    enrollments: Mapped[list["Enrollment"]] = relationship(
        back_populates="course"
    )

    quizzes: Mapped[list["Quiz"]] = relationship(
        back_populates="course"
    )


# ==========================================
# 3. LESSON MODEL
# ==========================================

class Lesson(Base):
    __tablename__ = "lessons"

    id: Mapped[int] = mapped_column(primary_key=True)

    course_id: Mapped[int] = mapped_column(
        ForeignKey("courses.id"), nullable=False
    )

    title: Mapped[str] = mapped_column(
        String, nullable=False
    )

    description: Mapped[str] = mapped_column(
        Text, nullable=False
    )

    video_url: Mapped[str | None] = mapped_column(
        String, nullable=True
    )

    content: Mapped[str | None] = mapped_column(
        Text, nullable=True
    )

    # Relationships
    course: Mapped["Course"] = relationship(
        back_populates="lessons"
    )

    progress_records: Mapped[list["Progress"]] = relationship(
        back_populates="lesson"
    )


# ==========================================
# 4. ENROLLMENT MODEL
# ==========================================

class Enrollment(Base):
    __tablename__ = "enrollments"

    __table_args__ = (
        UniqueConstraint(
            "student_id",
            "course_id",
            name="uq_student_course_enrollment"
        ),
    )

    id: Mapped[int] = mapped_column(primary_key=True)

    student_id: Mapped[int] = mapped_column(
        ForeignKey("users.id"), nullable=False
    )

    course_id: Mapped[int] = mapped_column(
        ForeignKey("courses.id"), nullable=False
    )

    enrollment_date: Mapped[datetime] = mapped_column(
        DateTime, server_default=func.now()
    )

    status: Mapped[str] = mapped_column(
        String, nullable=False
    )

    # Relationships
    student: Mapped["User"] = relationship(
        back_populates="enrollments"
    )

    course: Mapped["Course"] = relationship(
        back_populates="enrollments"
    )


# ==========================================
# 5. QUIZ MODEL
# ==========================================

class Quiz(Base):
    __tablename__ = "quizzes"

    __table_args__ = (
        CheckConstraint(
            "total_marks > 0 AND passing_marks >= 0 "
            "AND passing_marks <= total_marks",
            name="ck_quiz_marks"
        ),
    )

    id: Mapped[int] = mapped_column(primary_key=True)

    course_id: Mapped[int] = mapped_column(
        ForeignKey("courses.id"), nullable=False
    )

    title: Mapped[str] = mapped_column(
        String, nullable=False
    )

    description: Mapped[str] = mapped_column(
        Text, nullable=False
    )

    total_marks: Mapped[int] = mapped_column(
        Integer, nullable=False
    )

    passing_marks: Mapped[int] = mapped_column(
        Integer, nullable=False
    )

    # Relationships
    course: Mapped["Course"] = relationship(
        back_populates="quizzes"
    )

    questions: Mapped[list["Question"]] = relationship(
        back_populates="quiz"
    )


# ==========================================
# 6. QUESTION MODEL
# ==========================================

class Question(Base):
    __tablename__ = "questions"

    __table_args__ = (
        CheckConstraint(
            "correct_answer IN ('A', 'B', 'C', 'D')",
            name="ck_question_correct_answer"
        ),
        CheckConstraint(
            "marks > 0",
            name="ck_question_marks"
        ),
    )

    id: Mapped[int] = mapped_column(primary_key=True)

    quiz_id: Mapped[int] = mapped_column(
        ForeignKey("quizzes.id"), nullable=False
    )

    question_text: Mapped[str] = mapped_column(
        Text, nullable=False
    )

    option_a: Mapped[str] = mapped_column(
        String, nullable=False
    )

    option_b: Mapped[str] = mapped_column(
        String, nullable=False
    )

    option_c: Mapped[str] = mapped_column(
        String, nullable=False
    )

    option_d: Mapped[str] = mapped_column(
        String, nullable=False
    )

    correct_answer: Mapped[str] = mapped_column(
        String, nullable=False
    )

    marks: Mapped[int] = mapped_column(
        Integer, default=1, nullable=False
    )

    # Relationships
    quiz: Mapped["Quiz"] = relationship(
        back_populates="questions"
    )


# ==========================================
# 7. PROGRESS MODEL
# ==========================================

class Progress(Base):
    __tablename__ = "progress"

    __table_args__ = (
        UniqueConstraint(
            "student_id",
            "lesson_id",
            name="uq_student_lesson_progress"
        ),
    )

    id: Mapped[int] = mapped_column(primary_key=True)

    student_id: Mapped[int] = mapped_column(
        ForeignKey("users.id"), nullable=False
    )

    lesson_id: Mapped[int] = mapped_column(
        ForeignKey("lessons.id"), nullable=False
    )

    is_completed: Mapped[bool] = mapped_column(
        Boolean, default=False, nullable=False
    )

    completed_at: Mapped[datetime | None] = mapped_column(
        DateTime, nullable=True
    )

    # Relationships
    student: Mapped["User"] = relationship(
        back_populates="progress_records"
    )

    lesson: Mapped["Lesson"] = relationship(
        back_populates="progress_records"
    )