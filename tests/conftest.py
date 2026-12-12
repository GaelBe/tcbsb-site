import pytest
from django.contrib.auth.models import Group, User
from django.core.management import call_command

from apps.core.roles import MODERATORS_GROUP


@pytest.fixture
def seeded(db):
    call_command("seed_content", verbosity=0)


@pytest.fixture
def moderator(db):
    user = User.objects.create_user("modo", password="x", is_staff=True)
    user.groups.add(Group.objects.get(name=MODERATORS_GROUP))
    return user


@pytest.fixture
def moderator_client(client, moderator):
    client.force_login(moderator)
    return client


@pytest.fixture
def admin_client_(client, db):
    client.force_login(User.objects.create_superuser("root", password="x"))
    return client
