from django.db import migrations, models


class Migration(migrations.Migration):
    initial = True

    dependencies = []

    operations = [
        migrations.CreateModel(
            name="JobListing",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("company", models.CharField(max_length=160)),
                ("role", models.CharField(max_length=180)),
                ("location", models.CharField(blank=True, max_length=160)),
                ("skills", models.JSONField(blank=True, default=list)),
                ("salary_min", models.PositiveIntegerField(blank=True, null=True)),
                ("salary_max", models.PositiveIntegerField(blank=True, null=True)),
                ("salary_currency", models.CharField(default="INR", max_length=8)),
                ("experience_min_years", models.DecimalField(blank=True, decimal_places=1, max_digits=4, null=True)),
                ("experience_max_years", models.DecimalField(blank=True, decimal_places=1, max_digits=4, null=True)),
                ("description", models.TextField(blank=True)),
                ("source", models.CharField(choices=[("scraped", "Scraped"), ("seed", "Seed"), ("api", "API")], default="seed", max_length=40)),
                ("source_url", models.URLField(max_length=600, unique=True)),
                ("posted_at", models.DateTimeField(blank=True, null=True)),
                ("collected_at", models.DateTimeField(auto_now_add=True)),
                ("updated_at", models.DateTimeField(auto_now=True)),
            ],
            options={
                "ordering": ["-collected_at"],
            },
        ),
        migrations.AddIndex(
            model_name="joblisting",
            index=models.Index(fields=["role"], name="jobs_joblis_role_7e669f_idx"),
        ),
        migrations.AddIndex(
            model_name="joblisting",
            index=models.Index(fields=["company"], name="jobs_joblis_company_732c02_idx"),
        ),
        migrations.AddIndex(
            model_name="joblisting",
            index=models.Index(fields=["source"], name="jobs_joblis_source_9df4aa_idx"),
        ),
    ]

