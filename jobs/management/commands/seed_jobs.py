from datetime import date, timedelta
from django.core.management.base import BaseCommand
from jobs.models import Company, JobPosting


class Command(BaseCommand):
    help = "Seeds the database with sample companies and job postings for demo purposes."

    def handle(self, *args, **options):
        companies_data = [
            {"name": "Northwind Analytics", "location": "Austin, TX",
             "website": "https://example.com/northwind",
             "logo_url": "https://via.placeholder.com/100?text=NW"},
            {"name": "Cobalt Cloud Systems", "location": "Remote",
             "website": "https://example.com/cobalt",
             "logo_url": "https://via.placeholder.com/100?text=CC"},
            {"name": "Fernbridge Health", "location": "Boston, MA",
             "website": "https://example.com/fernbridge",
             "logo_url": "https://via.placeholder.com/100?text=FH"},
        ]

        companies = []
        for data in companies_data:
            company, _ = Company.objects.get_or_create(name=data["name"], defaults=data)
            companies.append(company)

        jobs_data = [
            {
                "company": companies[0], "title": "Backend Engineer (Django)",
                "job_type": "FULL", "required_skills": "Python, Django, SQL, REST",
                "salary_range": "$95,000 - $120,000",
                "description": "Build and maintain APIs powering our analytics dashboards. "
                                "You'll work closely with data engineering to ship reliable, "
                                "well-tested Django services.",
                "location": "Austin, TX", "is_active": True,
            },
            {
                "company": companies[1], "title": "Full-Stack Developer",
                "job_type": "REMOTE", "required_skills": "Python, React, Django, JavaScript",
                "salary_range": "$100,000 - $130,000",
                "description": "Own features end-to-end across a Django backend and a "
                                "React frontend for our cloud orchestration platform.",
                "location": "Remote", "is_active": True,
            },
            {
                "company": companies[2], "title": "Data Engineering Intern",
                "job_type": "INTERN", "required_skills": "Python, SQL, Pandas",
                "salary_range": "$25/hr",
                "description": "Support the data team with ETL pipeline development and "
                                "reporting automation. Great fit for students entering "
                                "their final year.",
                "location": "Boston, MA", "is_active": True,
            },
            {
                "company": companies[0], "title": "Frontend Engineer (React)",
                "job_type": "PART", "required_skills": "React, JavaScript, CSS, Bootstrap",
                "salary_range": "$50/hr",
                "description": "Help modernize our internal admin tools with a fresh "
                                "React + Bootstrap 5 interface.",
                "location": "Austin, TX", "is_active": True,
            },
        ]

        created = 0
        for data in jobs_data:
            data.setdefault("application_deadline", date.today() + timedelta(days=30))
            _, was_created = JobPosting.objects.get_or_create(
                title=data["title"], company=data["company"], defaults=data
            )
            created += int(was_created)

        self.stdout.write(self.style.SUCCESS(
            f"Seed complete. {len(companies)} companies ensured, {created} new job postings created."
        ))