
from rest_framework.permissions import BasePermission
from .models import Employee


def get_employee(user):
    if not user or not user.is_authenticated:
        return None
    return Employee.objects.filter(user=user).first()


class IsSuperAdmin(BasePermission):
    def has_permission(self, request, view):
        employee = get_employee(request.user)
        return bool(
            request.user.is_superuser
            or (employee and employee.role == 'ADMIN')
        )


class IsHR(BasePermission):
    def has_permission(self, request, view):
        employee = get_employee(request.user)
        return bool(employee and employee.role == 'HR')


class IsTeamLead(BasePermission):
    def has_permission(self, request, view):
        employee = get_employee(request.user)
        return bool(employee and employee.role == 'TEAM_LEAD')


class IsEmployee(BasePermission):
    def has_permission(self, request, view):
        employee = get_employee(request.user)
        return bool(employee and employee.role == 'EMPLOYEE')


class IsHROrSuperAdmin(BasePermission):
    def has_permission(self, request, view):
        employee = get_employee(request.user)
        return bool(
            request.user.is_superuser
            or (
                employee
                and employee.role in ['ADMIN', 'HR']
            )
        )


class IsHROrTeamLead(BasePermission):
    def has_permission(self, request, view):
        employee = get_employee(request.user)
        return bool(
            employee
            and employee.role in ['HR', 'TEAM_LEAD']
        )

class IsHROrSuperAdminOrTeamLead(BasePermission):
    def has_permission(self, request, view):
        employee = get_employee(request.user)
        return bool(
            request.user.is_superuser
            or (
                employee
                and employee.role in ['ADMIN', 'HR', 'TEAM_LEAD']
            )
        )