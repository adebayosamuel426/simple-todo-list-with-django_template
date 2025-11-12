from django.contrib.auth.models import User
class UserForm(forms.ModelForm):
password = forms.CharField(widget=forms.PasswordInput())
class Meta():
model = User
fields = ('username','password','email')

from django.contrib.auth import authenticate, login

def my_view(request):
username = request.POST["username"]
password = request.POST["password"]
user = authenticate(request, username=username, password=password)
if user is not None:
login(request, user) # Redirect to a success page.
...
else: # Return an 'invalid login' error message.
...

from app.forms import UserForm
def register(request):
if request.method == "POST":
user_form = UserForm(data=request.POST)
if user_form.is_valid():
user = user_form.save()
user.set_password(user.password)
user.save()
else:
print(user_form.errors)
return redirect("/login/")
else:
user_form = UserForm()
return render(request, "app/registration.html", {"user_form": user_form})
