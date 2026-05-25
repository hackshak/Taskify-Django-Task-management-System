from .models import ActivityLog


def create_activity_log(action, user=None, workspace=None, project=None, task=None):
    if task and not project:
        project = task.project

    if project and not workspace:
        workspace = project.workspace

    return ActivityLog.objects.create(
        workspace=workspace,
        project=project,
        task=task,
        user=user,
        action=action,
    )