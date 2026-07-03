from django.core.management.base import BaseCommand, CommandError

from apps.jobs.services.collector import collect_from_url, seed_job_listings


class Command(BaseCommand):
    help = "Collect job listings from configured HTML sources or load seed data."

    def add_arguments(self, parser):
        parser.add_argument("--url", action="append", default=[], help="HTML page URL containing job cards.")
        parser.add_argument("--seed", action="store_true", help="Load deterministic starter listings.")

    def handle(self, *args, **options):
        if not options["seed"] and not options["url"]:
            raise CommandError("Provide --seed or at least one --url.")

        totals = {"created": 0, "updated": 0, "seen": 0}

        if options["seed"]:
            result = seed_job_listings()
            totals["created"] += result["created"]
            totals["updated"] += result["updated"]

        for url in options["url"]:
            result = collect_from_url(url)
            totals["created"] += result["created"]
            totals["updated"] += result["updated"]
            totals["seen"] += result["seen"]

        self.stdout.write(
            self.style.SUCCESS(
                f"Job collection complete: {totals['created']} created, "
                f"{totals['updated']} updated, {totals['seen']} scraped cards seen."
            )
        )

