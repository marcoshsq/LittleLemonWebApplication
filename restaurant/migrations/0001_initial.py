from django.db import migrations, models
class Migration(migrations.Migration):
    initial = True
    dependencies = []
    operations = [migrations.CreateModel(name='Menu', fields=[('id', models.BigAutoField(primary_key=True, serialize=False, auto_created=True, verbose_name='ID')), ('title', models.CharField(max_length=255)), ('price', models.DecimalField(max_digits=6, decimal_places=2)), ('inventory', models.PositiveIntegerField())]), migrations.CreateModel(name='Booking', fields=[('id', models.BigAutoField(primary_key=True, serialize=False, auto_created=True, verbose_name='ID')), ('name', models.CharField(max_length=255)), ('no_of_guests', models.PositiveIntegerField()), ('booking_date', models.DateTimeField())])]
