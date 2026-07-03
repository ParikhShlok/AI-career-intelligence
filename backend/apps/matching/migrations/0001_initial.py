from django.conf import settings
from django.db import migrations, models
import django.db.models.deletion


class Migration(migrations.Migration):
    initial = True

    dependencies = [
        ("jobs", "0001_initial"),
        ("resumes", "0001_initial"),
        migrations.swappable_dependency(settings.AUTH_USER_MODEL),
    ]

    operations = [
        migrations.CreateModel(
            name="MatchResult",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("match_percentage", models.DecimalField(decimal_places=2, max_digits=5)),
                ("matched_skills", models.JSONField(blank=True, default=list)),
                ("missing_skills", models.JSONField(blank=True, default=list)),
                ("extra_resume_skills", models.JSONField(blank=True, default=list)),
                ("created_at", models.DateTimeField(auto_now_add=True)),
                ("job", models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name="match_results", to="jobs.joblisting")),
                ("resume", models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name="match_results", to="resumes.resume")),
                ("user", models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name="match_results", to=settings.AUTH_USER_MODEL)),
            ],
            options={
                "ordering": ["-match_percentage", "-created_at"],
            },
        ),
        migrations.AddIndex(
            model_name="matchresult",
            index=models.Index(fields=["user", "resume"], name="matching_ma_user_id_99b9c8_idx"),
        ),
        migrations.AddIndex(
            model_name="matchresult",
            index=models.Index(fields=["job"], name="matching_ma_job_id_f6ab84_idx"),
        ),
    ]

