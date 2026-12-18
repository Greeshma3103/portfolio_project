from django.db import migrations


def add_portfolio_content(apps, schema_editor):
    PortfolioProfile = apps.get_model("main", "PortfolioProfile")
    Education = apps.get_model("main", "Education")
    Skill = apps.get_model("main", "Skill")
    Project = apps.get_model("main", "Project")
    Certification = apps.get_model("main", "Certification")

    PortfolioProfile.objects.get_or_create(
        name="Greeshma",
        defaults={
            "role": "Python & Django Developer | Computer Science Student",
            "introduction": (
                "A curious computer science student who loves turning ideas into "
                "useful, elegant web experiences."
            ),
            "about": (
                "I’m Greeshma, a computer science student who enjoys bringing ideas "
                "to life with software. I’m especially drawn to Python and web "
                "development, where careful problem-solving meets experiences "
                "people can use every day."
            ),
            "objective": (
                "My goal is to keep growing as a developer, contribute to meaningful "
                "software, and learn from people who care about building it well."
            ),
            "interests": "Python, Django, Web development, Problem solving",
            "problem_solving": (
                "I enjoy untangling a problem, understanding the people it affects, "
                "and shaping a practical solution one thoughtful step at a time."
            ),
        },
    )

    Education.objects.get_or_create(
        degree="B.Tech Computer Science and Engineering",
        institution="Srinivasa Ramanujan Institute of Technology and Sciences",
        defaults={
            "start_year": "2024",
            "end_year": "Present",
            "grade": "CGPA: 8.5",
            "display_order": 0,
        },
    )
    Education.objects.get_or_create(
        degree="Intermediate",
        institution="Narayana Jr College",
        defaults={
            "start_year": "2022",
            "end_year": "2024",
            "grade": "CGPA: 9.3",
            "display_order": 1,
        },
    )
    Education.objects.get_or_create(
        degree="10th",
        institution="Vignan E.M High School",
        defaults={
            "start_year": "2022",
            "end_year": "",
            "grade": "CGPA: 8.9",
            "display_order": 2,
        },
    )

    skills = [
        ("Python", "Py"),
        ("C Programming", "C"),
        ("Java", "Ja"),
        ("SQL", "SQL"),
        ("HTML", "H"),
        ("CSS", "C"),
        ("Django", "Dj"),
    ]
    for order, (name, icon_label) in enumerate(skills):
        Skill.objects.get_or_create(
            name=name,
            defaults={"icon_label": icon_label, "display_order": order},
        )

    projects = [
        (
            "Smart Daily Expense Tracker",
            "smart-daily-expense-tracker",
            "A sample project for recording everyday expenses, organizing spending, and reviewing personal budgets.",
            "Python, Django, SQLite",
        ),
        (
            "Django To-Do Management System",
            "django-to-do-management-system",
            "A sample task-management project for organizing to-dos, tracking progress, and keeping daily work in one place.",
            "Python, Django, HTML, CSS",
        ),
        (
            "Online Shopping Website",
            "online-shopping-website",
            "A sample shopping experience with a browsable catalog, product details, and a streamlined path to checkout.",
            "Python, Django, JavaScript, SQLite",
        ),
    ]
    for order, (title, slug, description, technologies) in enumerate(projects):
        Project.objects.get_or_create(
            slug=slug,
            defaults={
                "title": title,
                "description": description,
                "technologies": technologies,
                "display_order": order,
            },
        )

    certifications = [
        "Basics of SQL and Database Management",
        "Java Programming Fundamentals",
        "Introduction to Python Programming",
        "AWS Academy Graduate – Machine Learning for NLP",
    ]
    for order, title in enumerate(certifications):
        Certification.objects.get_or_create(
            title=title,
            defaults={"organization": "", "display_order": order},
        )


def remove_portfolio_content(apps, schema_editor):
    PortfolioProfile = apps.get_model("main", "PortfolioProfile")
    Education = apps.get_model("main", "Education")
    Skill = apps.get_model("main", "Skill")
    Project = apps.get_model("main", "Project")
    Certification = apps.get_model("main", "Certification")

    PortfolioProfile.objects.filter(name="Greeshma").delete()
    Education.objects.filter(
        degree="B.Tech Computer Science and Engineering",
        institution="Srinivasa Ramanujan Institute of Technology and Sciences",
    ).delete()
    Education.objects.filter(
        degree="Intermediate",
        institution="Narayana Jr College",
    ).delete()
    Education.objects.filter(
        degree="10th",
        institution="Vignan E.M High School",
    ).delete()
    Skill.objects.filter(
        name__in=["Python", "C Programming", "Java", "SQL", "HTML", "CSS", "Django"]
    ).delete()
    Project.objects.filter(
        slug__in=[
            "smart-daily-expense-tracker",
            "django-to-do-management-system",
            "online-shopping-website",
        ]
    ).delete()
    Certification.objects.filter(
        title__in=[
            "Basics of SQL and Database Management",
            "Java Programming Fundamentals",
            "Introduction to Python Programming",
            "AWS Academy Graduate – Machine Learning for NLP",
        ]
    ).delete()


class Migration(migrations.Migration):
    dependencies = [
        ("main", "0002_alter_certification_organization"),
    ]

    operations = [
        migrations.RunPython(add_portfolio_content, remove_portfolio_content),
    ]
