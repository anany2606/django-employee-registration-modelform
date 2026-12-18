import django.core.validators
from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('model_form_app', '0001_initial'),
    ]

    operations = [
        migrations.AddField(
            model_name='emp',
            name='Govt_id',
            field=models.FileField(default='', upload_to='govt_ids/'),
            preserve_default=False,
        ),
        migrations.AddField(
            model_name='emp',
            name='Languages',
            field=models.TextField(default=''),
            preserve_default=False,
        ),
        migrations.AddField(
            model_name='emp',
            name='Nationality',
            field=models.CharField(default='', max_length=100),
            preserve_default=False,
        ),
        migrations.AlterField(
            model_name='emp',
            name='Gender',
            field=models.CharField(
                max_length=10,
                validators=[
                    django.core.validators.RegexValidator(
                        message='Enter a valid gender (Male, Female, or Other).',
                        regex='^(Male|Female|Other|male|female|other)$',
                    )
                ],
            ),
        ),
    ]
