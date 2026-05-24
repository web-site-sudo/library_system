from django.db import models

# ---------------------------------------------------------
# Independent Entities (Lookup Tables / Referenced First)
# ---------------------------------------------------------

class Category(models.Model):
    category_id = models.AutoField(primary_key=True)
    category_name = models.CharField(max_length=150)

    def __str__(self):
        return self.category_name

class Publisher(models.Model):
    publisher_id = models.AutoField(primary_key=True)
    publisher_name = models.CharField(max_length=200)
    publication_language = models.CharField(max_length=100)
    publication_type = models.CharField(max_length=100)

    def __str__(self):
        return self.publisher_name

class Location(models.Model):
    location_id = models.AutoField(primary_key=True)
    shelf_no = models.CharField(max_length=50)
    shelf_name = models.CharField(max_length=100)
    floor_no = models.IntegerField()

    def __str__(self):
        return f"{self.shelf_name} (Floor {self.floor_no})"

class Author(models.Model):
    author_id = models.AutoField(primary_key=True)
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)

    def __str__(self):
        return f"{self.first_name} {self.last_name}"

class MemberStatus(models.Model):
    active_status_id = models.AutoField(primary_key=True)
    account_type = models.CharField(max_length=100)
    account_status = models.CharField(max_length=100)
    membership_start_date = models.DateField()
    membership_end_date = models.DateField()

    def __str__(self):
        return f"{self.account_type} - {self.account_status}"

class BookRequestStatus(models.Model):
    available_status_id = models.AutoField(primary_key=True)
    available_status = models.CharField(max_length=100)
    nearest_available_date = models.DateField(null=True, blank=True)

    def __str__(self):
        return self.available_status

class LibraryStaff(models.Model):
    issued_by_id = models.AutoField(primary_key=True)
    staff_name = models.CharField(max_length=150)
    staff_designation = models.CharField(max_length=100)

    def __str__(self):
        return self.staff_name


# ---------------------------------------------------------
# Core Entities (With Foreign Keys)
# ---------------------------------------------------------

class Book(models.Model):
    book_id = models.AutoField(primary_key=True)
    isbn_code = models.CharField(max_length=20, unique=True)
    book_title = models.CharField(max_length=255)
    category = models.ForeignKey(Category, on_delete=models.CASCADE)
    publisher = models.ForeignKey(Publisher, on_delete=models.CASCADE)
    publication_year = models.IntegerField()
    book_edition = models.CharField(max_length=50)
    copies_total = models.PositiveIntegerField()
    copies_available = models.PositiveIntegerField()
    location = models.ForeignKey(Location, on_delete=models.SET_NULL, null=True)
    
    # Django handles the book_author junction table automatically with ManyToManyField
    authors = models.ManyToManyField(Author, related_name='books')

    def __str__(self):
        return self.book_title

class Member(models.Model):
    member_id = models.AutoField(primary_key=True)
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    city = models.CharField(max_length=100)
    mobile_no = models.CharField(max_length=20)
    email_id = models.EmailField(unique=True)
    date_of_birth = models.DateField()
    active_status = models.ForeignKey(MemberStatus, on_delete=models.PROTECT)

    def __str__(self):
        return f"{self.first_name} {self.last_name}"


# ---------------------------------------------------------
# Transactional Entities (Issues, Requests, Fines)
# ---------------------------------------------------------

class BookIssue(models.Model):
    issue_id = models.AutoField(primary_key=True)
    book = models.ForeignKey(Book, on_delete=models.CASCADE)
    member = models.ForeignKey(Member, on_delete=models.CASCADE)
    issue_date = models.DateField()
    return_date = models.DateField()
    issue_status = models.CharField(max_length=50)
    issued_by = models.ForeignKey(LibraryStaff, on_delete=models.SET_NULL, null=True)

    def __str__(self):
        return f"Issue: {self.book.book_title} to {self.member.first_name}"

class BookRequest(models.Model):
    request_id = models.AutoField(primary_key=True)
    book = models.ForeignKey(Book, on_delete=models.CASCADE)
    member = models.ForeignKey(Member, on_delete=models.CASCADE)
    request_date = models.DateField(auto_now_add=True)
    available_status = models.ForeignKey(BookRequestStatus, on_delete=models.SET_NULL, null=True)

    def __str__(self):
        return f"Req: {self.book.book_title} by {self.member.first_name}"

class FineDue(models.Model):
    fine_id = models.AutoField(primary_key=True)
    member = models.ForeignKey(Member, on_delete=models.CASCADE)
    issue = models.ForeignKey(BookIssue, on_delete=models.CASCADE)
    fine_date = models.DateField()
    fine_total = models.DecimalField(max_digits=8, decimal_places=2)

    def __str__(self):
        return f"Fine: {self.fine_total} for {self.member.first_name}"

class FinePayment(models.Model):
    fine_payment_id = models.AutoField(primary_key=True)
    member = models.ForeignKey(Member, on_delete=models.CASCADE)
    payment_date = models.DateField(auto_now_add=True)
    payment_amount = models.DecimalField(max_digits=8, decimal_places=2)

    def __str__(self):
        return f"Payment: {self.payment_amount} by {self.member.first_name}"