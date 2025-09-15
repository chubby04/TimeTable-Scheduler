from django import forms
from .models import TimeTable

class TimeTableForm(forms.ModelForm):
    class Meta:
        model = TimeTable
        fields = '__all__'

    def clean(self):
        cleaned_data = super().clean()
        YearOfStudy = cleaned_data.get('YearOfStudy')
        CourseName = cleaned_data.get('CourseName')
        Day = cleaned_data.get('Day')
        Timestart = cleaned_data.get('Timestart')
        TimeEnd = cleaned_data.get('TimeEnd')
        Instructor = cleaned_data.get('Instructor')
        Venue = cleaned_data.get('Venue')

        if TimeTable.objects.filter(Instructor=Instructor, Day=Day, Timestart=Timestart, TimeEnd=TimeEnd).exists():
            raise forms.ValidationError('This instructor is already scheduled for the given time slot.')
        if TimeTable.objects.filter(Venue=Venue, Day=Day, Timestart=Timestart, TimeEnd=TimeEnd).exists():
            raise forms.ValidationError('This venue is already occupied for the given time slot.')
        return cleaned_data
