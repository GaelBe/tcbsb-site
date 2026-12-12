from django import forms

from apps.core.models import ContactMessage


class ContactForm(forms.ModelForm):
    # Champ piège invisible : les robots le remplissent, les humains non.
    website = forms.CharField(
        required=False,
        label="Ne pas remplir",
        widget=forms.TextInput(attrs={"tabindex": "-1", "autocomplete": "off"}),
    )
    consent = forms.BooleanField(
        label=("J'accepte que mes informations soient utilisées par le club uniquement pour répondre à ma demande."),
        required=True,
    )

    class Meta:
        model = ContactMessage
        fields = ["name", "email", "phone", "subject", "message"]
        widgets = {
            "name": forms.TextInput(attrs={"autocomplete": "name"}),
            "email": forms.EmailInput(attrs={"autocomplete": "email"}),
            "phone": forms.TextInput(attrs={"autocomplete": "tel", "inputmode": "tel"}),
            "message": forms.Textarea(attrs={"rows": 6}),
        }

    def is_spam(self) -> bool:
        return bool(self.cleaned_data.get("website"))
