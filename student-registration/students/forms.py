from django import forms

class StudentForm(forms.Form):

    student_name = forms.CharField(label="Student Name")
    student_id = forms.CharField(label="Student ID")

    major = forms.ChoiceField(choices=[
        ("", "Select your major"),
        ("Software Development", "Software Development"),
        ("Computer Science", "Computer Science"),
        ("Cybersecurity", "Cybersecurity"),
        ("Business", "Business"),
        ("Nursing", "Nursing"),
        ("Other", "Other"),
    ])

    class_standing = forms.ChoiceField(
        choices=[
            ("Freshman", "Freshman"),
            ("Sophomore", "Sophomore"),
            ("Junior", "Junior"),
            ("Senior", "Senior"),
        ],
        widget=forms.RadioSelect
    )

    languages = forms.MultipleChoiceField(
        label="Programming Languages Known",
        choices=[
            ("Python", "Python"),
            ("Java", "Java"),
            ("JavaScript", "JavaScript"),
            ("C++", "C++"),
            ("SQL", "SQL"),
            ("C#", "C#"),
        ],
        widget=forms.CheckboxSelectMultiple,
        required=False
    )

    graduation_year = forms.IntegerField(
        label="Expected Graduation Year"
    )

    comments = forms.CharField(
        widget=forms.Textarea,
        required=False
    )