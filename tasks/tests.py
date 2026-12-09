from datetime import timedelta

from django.contrib.auth import get_user_model
from django.core.management import call_command
from django.test import TestCase
from django.urls import reverse
from django.utils import timezone

from tasks.models import Position, Task, TaskType

Worker = get_user_model()


class TaskManagerTests(TestCase):
    def setUp(self):
        self.position = Position.objects.create(name="Backend Developer")
        self.other_position = Position.objects.create(name="QA Engineer")
        self.task_type = TaskType.objects.create(name="Feature")
        self.other_task_type = TaskType.objects.create(name="Bug")

        self.staff_user = Worker.objects.create_user(
            username="lead_dev",
            password="StrongPassword123!",
            position=self.position,
            is_staff=True,
        )
        self.assignee_user = Worker.objects.create_user(
            username="worker_one",
            password="StrongPassword123!",
            position=self.position,
        )
        self.outsider_user = Worker.objects.create_user(
            username="worker_two",
            password="StrongPassword123!",
            position=self.other_position,
        )

        self.task = Task.objects.create(
            name="Implement API endpoint",
            description="Build task toggle view and tests",
            deadline=timezone.now() + timedelta(days=3),
            priority=Task.Priority.HIGH,
            task_type=self.task_type,
            is_completed=False,
        )
        self.task.assignees.add(self.assignee_user)

    def _task_payload(self, name="New Task", task_type=None, assignees=None):
        return {
            "name": name,
            "description": "Task description",
            "deadline": (timezone.now() + timedelta(days=5)).strftime(
                "%Y-%m-%dT%H:%M"
            ),
            "priority": Task.Priority.MEDIUM,
            "task_type": (task_type or self.task_type).pk,
            "assignees": [w.pk for w in (assignees or [self.assignee_user])],
            "is_completed": False,
        }

    def test_dashboard_opens_for_authenticated_user(self):
        self.client.force_login(self.assignee_user)
        response = self.client.get(reverse("tasks:index"))
        self.assertEqual(response.status_code, 200)

    def test_login_required_redirects(self):
        protected_urls = [
            reverse("tasks:task-list"),
            reverse("tasks:task-detail", args=[self.task.pk]),
            reverse("tasks:task-create"),
            reverse("tasks:task-update", args=[self.task.pk]),
            reverse("tasks:task-delete", args=[self.task.pk]),
            reverse("tasks:worker-list"),
            reverse("tasks:worker-detail", args=[self.assignee_user.pk]),
            reverse("tasks:worker-create"),
            reverse("tasks:worker-update", args=[self.assignee_user.pk]),
            reverse("tasks:worker-delete", args=[self.assignee_user.pk]),
            reverse("tasks:position-list"),
            reverse("tasks:position-create"),
            reverse("tasks:position-update", args=[self.position.pk]),
            reverse("tasks:position-delete", args=[self.position.pk]),
            reverse("tasks:task-type-list"),
            reverse("tasks:task-type-create"),
            reverse("tasks:task-type-update", args=[self.task_type.pk]),
            reverse("tasks:task-type-delete", args=[self.task_type.pk]),
        ]
        for url in protected_urls:
            response = self.client.get(url)
            self.assertEqual(response.status_code, 302)
            self.assertIn(reverse("login"), response["Location"])

    def test_task_list_search_and_pagination(self):
        self.client.force_login(self.assignee_user)
        for index in range(15):
            Task.objects.create(
                name=f"Batch Task {index}",
                description="Paginated item",
                deadline=timezone.now() + timedelta(days=2),
                priority=Task.Priority.LOW,
                task_type=self.other_task_type,
            )

        response = self.client.get(reverse("tasks:task-list"))
        self.assertEqual(response.status_code, 200)

        search_response = self.client.get(
            reverse("tasks:task-list"), {"name": "Batch Task 1"}
        )
        self.assertEqual(search_response.status_code, 200)
        self.assertContains(search_response, "Batch Task 1")
        self.assertNotContains(search_response, "Implement API endpoint")

        if search_response.context.get("is_paginated"):
            page_2 = self.client.get(
                reverse("tasks:task-list"), {"page": 2}
            )
            self.assertEqual(page_2.status_code, 200)

    def test_task_crud(self):
        self.client.force_login(self.staff_user)

        create_resp = self.client.post(
            reverse("tasks:task-create"),
            self._task_payload(name="Created Task"),
        )
        self.assertEqual(create_resp.status_code, 302)
        created = Task.objects.get(name="Created Task")

        update_resp = self.client.post(
            reverse("tasks:task-update", args=[created.pk]),
            self._task_payload(name="Updated Task"),
        )
        self.assertEqual(update_resp.status_code, 302)
        created.refresh_from_db()
        self.assertEqual(created.name, "Updated Task")

        delete_resp = self.client.post(
            reverse("tasks:task-delete", args=[created.pk])
        )
        self.assertEqual(delete_resp.status_code, 302)
        self.assertFalse(Task.objects.filter(pk=created.pk).exists())

    def test_worker_crud(self):
        self.client.force_login(self.staff_user)

        create_resp = self.client.post(
            reverse("tasks:worker-create"),
            {
                "username": "new_dev",
                "first_name": "Oleh",
                "last_name": "Koval",
                "email": "oleh@example.com",
                "position": self.position.pk,
                "password1": "ComplexPass!2026",
                "password2": "ComplexPass!2026",
            },
        )
        self.assertEqual(create_resp.status_code, 302)
        worker = Worker.objects.get(username="new_dev")

        update_resp = self.client.post(
            reverse("tasks:worker-update", args=[worker.pk]),
            {
                "username": "new_dev",
                "first_name": "OlehUpdated",
                "last_name": "Koval",
                "email": "oleh@example.com",
                "position": self.other_position.pk,
            },
        )
        self.assertEqual(update_resp.status_code, 302)
        worker.refresh_from_db()
        self.assertEqual(worker.first_name, "OlehUpdated")

        delete_resp = self.client.post(
            reverse("tasks:worker-delete", args=[worker.pk])
        )
        self.assertEqual(delete_resp.status_code, 302)
        self.assertFalse(Worker.objects.filter(pk=worker.pk).exists())

    def test_position_crud(self):
        self.client.force_login(self.staff_user)

        create_resp = self.client.post(
            reverse("tasks:position-create"), {"name": "DevOps Engineer"}
        )
        self.assertEqual(create_resp.status_code, 302)
        pos = Position.objects.get(name="DevOps Engineer")

        update_resp = self.client.post(
            reverse("tasks:position-update", args=[pos.pk]),
            {"name": "Senior DevOps"},
        )
        self.assertEqual(update_resp.status_code, 302)
        pos.refresh_from_db()
        self.assertEqual(pos.name, "Senior DevOps")

        delete_resp = self.client.post(
            reverse("tasks:position-delete", args=[pos.pk])
        )
        self.assertEqual(delete_resp.status_code, 302)
        self.assertFalse(Position.objects.filter(pk=pos.pk).exists())

    def test_task_type_crud(self):
        self.client.force_login(self.staff_user)

        create_resp = self.client.post(
            reverse("tasks:task-type-create"), {"name": "Refactoring"}
        )
        self.assertEqual(create_resp.status_code, 302)
        tt = TaskType.objects.get(name="Refactoring")

        update_resp = self.client.post(
            reverse("tasks:task-type-update", args=[tt.pk]),
            {"name": "Code Cleanup"},
        )
        self.assertEqual(update_resp.status_code, 302)
        tt.refresh_from_db()
        self.assertEqual(tt.name, "Code Cleanup")

        delete_resp = self.client.post(
            reverse("tasks:task-type-delete", args=[tt.pk])
        )
        self.assertEqual(delete_resp.status_code, 302)
        self.assertFalse(TaskType.objects.filter(pk=tt.pk).exists())

    def test_toggle_get_not_allowed(self):
        self.client.force_login(self.assignee_user)
        response = self.client.get(
            reverse("tasks:task-toggle", args=[self.task.pk])
        )
        self.assertEqual(response.status_code, 405)

    def test_toggle_post_flips_status_for_assignee_and_staff(self):
        self.client.force_login(self.assignee_user)
        response = self.client.post(
            reverse("tasks:task-toggle", args=[self.task.pk])
        )
        self.assertEqual(response.status_code, 302)
        self.task.refresh_from_db()
        self.assertTrue(self.task.is_completed)

        self.client.force_login(self.staff_user)
        response = self.client.post(
            reverse("tasks:task-toggle", args=[self.task.pk])
        )
        self.assertEqual(response.status_code, 302)
        self.task.refresh_from_db()
        self.assertFalse(self.task.is_completed)

    def test_toggle_forbidden_for_non_assignee_non_staff(self):
        self.client.force_login(self.outsider_user)
        response = self.client.post(
            reverse("tasks:task-toggle", args=[self.task.pk])
        )
        self.assertEqual(response.status_code, 403)
        self.task.refresh_from_db()
        self.assertFalse(self.task.is_completed)


class DemoFixtureTests(TestCase):
    def test_demo_data_loads(self):
        call_command("loaddata", "demo_data", verbosity=0)
        self.assertEqual(Task.objects.count(), 6)
        self.assertEqual(Position.objects.count(), 3)
        self.assertEqual(TaskType.objects.count(), 3)
        self.assertEqual(Worker.objects.count(), 3)
