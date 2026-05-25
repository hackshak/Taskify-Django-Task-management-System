from .models import WorkspaceMember


ROLE_POWER = {
    WorkspaceMember.Role.MEMBER: 1,
    WorkspaceMember.Role.MANAGER: 2,
    WorkspaceMember.Role.ADMIN: 3,
    WorkspaceMember.Role.OWNER: 4,
}


def get_workspace_role(user, workspace):
    if not user or not user.is_authenticated:
        return None

    if workspace.owner_id == user.id:
        return WorkspaceMember.Role.OWNER

    membership = WorkspaceMember.objects.filter(
        workspace=workspace,
        user=user,
    ).first()

    if not membership:
        return None

    return membership.role


def is_workspace_member(user, workspace):
    return get_workspace_role(user, workspace) is not None


def has_role_at_least(user, workspace, minimum_role):
    user_role = get_workspace_role(user, workspace)

    if user_role is None:
        return False

    return ROLE_POWER[user_role] >= ROLE_POWER[minimum_role]


def is_owner(user, workspace):
    return get_workspace_role(user, workspace) == WorkspaceMember.Role.OWNER


def is_admin_or_owner(user, workspace):
    return has_role_at_least(
        user=user,
        workspace=workspace,
        minimum_role=WorkspaceMember.Role.ADMIN,
    )


def is_manager_or_above(user, workspace):
    return has_role_at_least(
        user=user,
        workspace=workspace,
        minimum_role=WorkspaceMember.Role.MANAGER,
    )