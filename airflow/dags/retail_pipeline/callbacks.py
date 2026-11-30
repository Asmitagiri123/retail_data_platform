"""What to do when a task fails."""
import logging

log = logging.getLogger(__name__)


def notify_failure(context: dict) -> None:
    """Called by Airflow after a task has failed (after all retries).

    In a real company this would send a Slack message or an email.
    Here it writes a clear alert line to the task log.
    """
    task_instance = context["task_instance"]
    log.error(
        "ALERT: task '%s' of DAG '%s' failed for run '%s' (attempt %s)",
        task_instance.task_id,
        task_instance.dag_id,
        context["run_id"],
        task_instance.try_number,
    )