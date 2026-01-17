import sys
import click

from .checks import (
    check_post_fields,
    check_post_not_found,
    check_posts_list,
    check_users_list,
)
from .config import Settings
from .report import save_report, summary


@click.group()
def main():
    pass


@main.command()
@click.option("--base-url", default=None, help="Base URL")
@click.option("--timeout", default=None, type=int, help="Timeout seconds")
@click.option("--report", "report_path", default=None, help="Report path")
def run(base_url, timeout, report_path):
    settings = Settings()
    base_url = base_url or settings.base_url
    timeout = timeout or settings.timeout
    report_path = report_path or settings.report_path

    results = [
        check_posts_list(base_url, timeout),
        check_users_list(base_url, timeout),
        check_post_fields(base_url, timeout),
        check_post_not_found(base_url, timeout),
    ]

    report_file = save_report(results, report_path)
    info = summary(results)

    click.echo(f"Total: {info['total']} | Passed: {info['passed']} | Failed: {info['failed']}")
    click.echo(f"Report: {report_file}")

    if info["failed"] > 0:
        sys.exit(1)
