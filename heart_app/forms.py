from django import forms

class InputForm(forms.Form):
    Age = forms.FloatField(
        label="Age",
        widget=forms.NumberInput(attrs={'class': 'form-control'})
    )
    Sex = forms.ChoiceField(
        choices=[('M', 'Male'), ('F', 'Female')],
        label="Sex",
        widget=forms.Select(attrs={'class': 'form-select'})
    )
    ChestPainType = forms.ChoiceField(
        choices=[('ATA','ATA'), ('NAP','NAP'), ('ASY','ASY')],
        label="Chest Pain Type",
        widget=forms.Select(attrs={'class': 'form-select'})
    )
    RestingBP = forms.FloatField(
        label="Resting Blood Pressure",
        widget=forms.NumberInput(attrs={'class': 'form-control'})
    )
    Cholesterol = forms.FloatField(
        label="Cholesterol",
        widget=forms.NumberInput(attrs={'class': 'form-control'})
    )
    FastingBS = forms.ChoiceField(
        choices=[('0','0'), ('1','1')],
        label="Fasting Blood Sugar",
        widget=forms.Select(attrs={'class': 'form-select'})
    )
    RestingECG = forms.ChoiceField(
        choices=[('Normal','Normal'), ('ST','ST')],
        label="Resting ECG",
        widget=forms.Select(attrs={'class': 'form-select'})
    )
    MaxHR = forms.FloatField(
        label="Max Heart Rate Achieved",
        widget=forms.NumberInput(attrs={'class': 'form-control'})
    )
    ExerciseAngina = forms.ChoiceField(
        choices=[('N','No'), ('Y','Yes')],
        label="Exercise Induced Angina",
        widget=forms.Select(attrs={'class': 'form-select'})
    )
    Oldpeak = forms.FloatField(
        label="Oldpeak",
        widget=forms.NumberInput(attrs={'class': 'form-control'})
    )
    ST_Slope = forms.ChoiceField(
        choices=[('Up','Up'), ('Flat','Flat'), ('Down','Down')],
        label="ST Slope",
        widget=forms.Select(attrs={'class': 'form-select'})
    )
    ModelChoice = forms.ChoiceField(
        choices=[
            ('Decision Tree', 'Decision Tree')
        ],
        label="Select Model",
        widget=forms.Select(attrs={'class': 'form-select'})
    )
