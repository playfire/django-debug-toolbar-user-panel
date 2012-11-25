from django import forms

from .utils import get_user_model


User = get_user_model()


class UserForm(forms.Form):
    val = forms.CharField(label='User.{id,username,email}')

    def get_lookup(self):
        val = self.cleaned_data['val']

        if '@' in val:
            return {'email': val}

        try:
            return {'pk': int(val)}
        except:
            return {'username': val}
