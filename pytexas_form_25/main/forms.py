from django import forms

class FormResponse(forms.Form):
    f_name = forms.CharField(label="First Name", max_length=50)
    l_name = forms.CharField(label="Last Name", max_length=50)
    email = forms.EmailField(label="email", max_length=50)
    CHOICE_A = 'A'
    CHOICE_B = 'B'
    CHOICE_C = 'C'
    CHOICE_D = 'D'
    Q_A_CHOICES = (
        (CHOICE_A, 'a'),
        (CHOICE_B, 'b'),
        (CHOICE_C, 'c'),
        (CHOICE_D, 'd')
    )
    question_a = forms.ChoiceField(
        label="Choose:",
        choices = Q_A_CHOICES,
        initial = CHOICE_A,
        widget=forms.RadioSelect
    )