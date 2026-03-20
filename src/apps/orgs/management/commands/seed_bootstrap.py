from django.core.management.base import BaseCommand
from django.contrib.auth import get_user_model
from apps.orgs.models import Organization, OrgRole, Membership

def slugify_underscore(name: str) -> str:
    return name.strip().lower().replace(" ", "_")

class Command(BaseCommand):
    help = "Seed initial org + admin user + default roles"

    def add_arguments(self, parser):
        parser.add_argument("--org", required=True)

    def handle(self, *args, **opts):
        org_name = opts["org"]
        org_slug = slugify_underscore(org_name)

        User = get_user_model()
        admin, _ = User.objects.get_or_create(username="admin", defaults={"email":"admin@example.com"})
        admin.set_password("admin")
        admin.is_staff = True
        admin.is_superuser = True
        admin.save()

        org, _ = Organization.objects.get_or_create(slug=org_slug, defaults={"name": org_name, "created_by": admin, "owner_user": admin})

        # Create/ensure membership for admin as Org Admin
        Membership.objects.get_or_create(
            org=org,
            user=admin,
            defaults={
                "role": OrgRole.ORG_ADMIN,
                "created_by": admin,
            },
        )

        self.stdout.write(self.style.SUCCESS(f"Seeded org={org.slug} and admin/admin"))

#        role_defs=[("CU","CustomerUser"),("CM","CustomerManager"),("EA","EmployeeAgent"),("EM","EmployeeManager"),("OA","OrgAdmin"),("AU","Auditor")]
#        roles={}
#        for code,name in role_defs:
#            r,_=OrgRole.objects.get_or_create(org=org, code=code, defaults={"name":name})
#            roles[code]=r

#        Membership.objects.get_or_create(org=org, user=admin, principal_type="EMPLOYEE", role=roles["OA"])
#        self.stdout.write(self.style.SUCCESS(f"Seeded org={org.slug} and admin/admin"))
