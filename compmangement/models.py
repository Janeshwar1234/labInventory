from django.db import models
from django.contrib.auth.models import User
from django.contrib.auth.models import AbstractBaseUser, BaseUserManager
from django.utils import timezone


class CustomUserManager(BaseUserManager):
    """Custom user manager for creating users"""
    def create_user(self, email, full_name, password=None):
        if not email:
            raise ValueError('Users must have an email address')
        
        user = self.model(
            email=self.normalize_email(email),
            full_name=full_name,
        )
        user.set_password(password)
        user.save(using=self._db)
        return user

    def create_superuser(self, email, full_name, password):
        user = self.create_user(email, full_name, password)
        user.is_staff = True
        user.is_superuser = True
        user.save(using=self._db)
        return user


class CustomUser(AbstractBaseUser):
    """Custom User Model with email as username"""
    email = models.EmailField(unique=True)
    full_name = models.CharField(max_length=100)
    is_active = models.BooleanField(default=True)
    is_staff = models.BooleanField(default=False)
    is_superuser = models.BooleanField(default=False)
    date_joined = models.DateTimeField(default=timezone.now)
    
    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = ['full_name']
    
    objects = CustomUserManager()
    
    def has_perm(self, perm, obj=None):
        return self.is_superuser
    
    def has_module_perms(self, app_label):
        return self.is_superuser
    
    def __str__(self):
        return self.email


class ComputerUnit(models.Model):
    """Model for individual computer units in a lab"""
    STATUS_CHOICES = [
        ('working', 'Working'),
        ('not_working', 'Not Working'),
    ]
    
    unit_number = models.IntegerField()
    assigned_to = models.CharField(max_length=100, blank=True, default='Unassigned')
    is_working = models.BooleanField(default=True)
    issue_description = models.TextField(blank=True, null=True)
    lab = models.ForeignKey('Lab', related_name='computer_units', on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['unit_number']
        unique_together = ['lab', 'unit_number']
    
    def __str__(self):
        return f"{self.lab.lab_name} - Unit {self.unit_number}"


class Lab(models.Model):
    """Main model for lab inventory"""
    lab_name = models.CharField(max_length=100, unique=True)
    created_by = models.ForeignKey('CustomUser', on_delete=models.SET_NULL, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    # Equipment counts
    num_computers = models.IntegerField(default=0)
    num_monitors = models.IntegerField(default=0)
    num_mouse = models.IntegerField(default=0)
    num_keyboards = models.IntegerField(default=0)
    num_chairs = models.IntegerField(default=0)
    num_cables = models.IntegerField(default=0)
    num_cpu = models.IntegerField(default=0)
    
    # Lab requirements and notes
    issues_in_lab = models.TextField(blank=True, null=True)
    future_requirements = models.TextField(blank=True, null=True)
    immediate_requirements = models.TextField(blank=True, null=True)
    
    class Meta:
        ordering = ['-created_at']
    
    def __str__(self):
        return self.lab_name
    
    def get_detailed_inventory(self):
        """Returns computer units as JSON-serializable list"""
        units = self.computer_units.all()
        return [
            {
                'unit': unit.unit_number,
                'assignedTo': unit.assigned_to,
                'isWorking': unit.is_working,
                'issue': unit.issue_description or None
            }
            for unit in units
        ]






















































































    