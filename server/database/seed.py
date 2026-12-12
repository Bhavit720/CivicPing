
import os
from pathlib import Path

from dotenv import load_dotenv
from sqlalchemy import select
from werkzeug.security import generate_password_hash

from schema import SessionLocal, Users, UserRole

BASE_DIR = Path(__file__).resolve().parent.parent
load_dotenv(BASE_DIR / ".env")


def seed_super_admin_role(db):
    role = db.scalar(
        select(UserRole).where(UserRole.code == "SUPER_ADMIN")
    )

    if role:
        return role

    role = UserRole(
        name="Super Admin",
        code="SUPER_ADMIN"
    )

    db.add(role)
    db.flush()  # Generate the role ID without committing.

    return role


def seed_admin(db, role):
    email = os.getenv("ADMIN_EMAIL", "admin@example.com")
    password = os.getenv("ADMIN_PASSWORD")
    name = os.getenv("ADMIN_NAME", "System Administrator")

    if not password:
        raise ValueError("ADMIN_PASSWORD is missing from .env")

    existing = db.scalar(
        select(Users).where(Users.email == email)
    )

    if existing:
        print("Admin already exists. Skipping.")
        return

    admin = Users(
        name=name,
        email=email,
        password_hash=generate_password_hash(password),
        auth_provider="local",
        user_role_mst_id=role.id,
    )

    db.add(admin)
    print("Super Admin user seeded successfully!")


def run_seeds():
    with SessionLocal() as db:
        try:
            # 1. Create or retrieve Super Admin role
            role = seed_super_admin_role(db)

            # 2. Create initial admin user
            seed_admin(db, role)

            # 3. Commit everything
            db.commit()

            print("Seeding completed successfully!")

        except Exception:
            db.rollback()
            raise


if __name__ == "__main__":
    run_seeds()
