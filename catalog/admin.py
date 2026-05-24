from django.contrib import admin
from .models import (
    Category, Publisher, Location, Author, MemberStatus, 
    BookRequestStatus, LibraryStaff, Book, Member, 
    BookIssue, BookRequest, FineDue, FinePayment
)

# A clean way to register all models at once
models_to_register = [
    Category, Publisher, Location, Author, MemberStatus, 
    BookRequestStatus, LibraryStaff, Book, Member, 
    BookIssue, BookRequest, FineDue, FinePayment
]

for model in models_to_register:
    admin.site.register(model)