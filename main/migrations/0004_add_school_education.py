from django.db import migrations


def add_school_education(apps, schema_editor):
    Education = apps.get_model("main", "Education")

    Education.objects.update_or_create(
        degree="Intermediate",
        institution="Narayana Jr College",
        defaults={
            "start_year": "2022",
            "end_year": "2024",
            "grade": "CGPA: 9.3",
            "display_order": 1,
        },
    )
    Education.objects.update_or_create(
        degree="10th",
        institution="Vignan E.M High School",
        defaults={
            "start_year": "2022",
            "end_year": "",
            "grade": "CGPA: 8.9",
            "display_order": 2,
        },
    )


def remove_school_education(apps, schema_editor):
    Education = apps.get_model("main", "Education")
    Education.objects.filter(
        degree="Intermediate",
        institution="Narayana Jr College",
    ).delete()
    Education.objects.filter(
        degree="10th",
        institution="Vignan E.M High School",
    ).delete()


class Migration(migrations.Migration):
    dependencies = [
        ("main", "0003_seed_portfolio_content"),
    ]

    operations = [
        migrations.RunPython(add_school_education, remove_school_education),
    ]
