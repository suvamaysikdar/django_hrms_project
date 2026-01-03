from django.contrib import admin
from django.contrib.auth.models import User, Group

# Remove default auth models from admin
admin.site.unregister(User)
admin.site.unregister(Group)
