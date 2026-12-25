import sys
from pathlib import Path
from getpass import getpass

PROJECT_ROOT = Path(__file__).resolve().parents[1]
BACKEND_PATH = PROJECT_ROOT / "backend"
sys.path.insert(0,str(BACKEND_PATH ))

from sqlalchemy import select
from sqlalchemy.exc import IntegrityError

from app.db.session import SessionLocal
from app.db.orm_models import User, Role
from app.core.security import get_password_hash

def create_admin():
    db = SessionLocal()

    try:
        admin_role = db.scalar(
            select(Role).where(Role.role_name == "Admin")
        )

        if admin_role is None:
            print("Error: Admin Role does not exist")
            return

        existing_admin = db.scalar(
            select(User).where(User.role_id == admin_role.role_id)
        )

        if existing_admin:
            print("An Admin already exists")
            return

        username=  input("Enter admin username: ").strip()
        email = input("enter admin email: ").strip().lower()

        if not username or not email:
            print("Username and email cannot be empty")
            return

        existing_user = db.scalar(
            select(User).where(User.email == email)
        )

        if existing_user:
            print("This email is already registered")
            return 

        password = getpass("Enter admin password: ")
        confirm_password = getpass("Confirm admin password: ")


        if len(password) < 8:
            print("Password must have atleast 8 characters")
            return 
        
        if password != confirm_password:
            print("Passwords do not match")
            return

        hashed_password = get_password_hash(password)

        admin = User(
            username=username,
            email=email,
            password_hash = hashed_password,
            role_id=admin_role.role_id
        )

        db.add(admin)
        db.commit()
        db.refresh(admin)

        print("\nAdministrator created successfully!")
        print(f"User ID: {admin.user_id}")
        print(f"Username: {admin.username}")
        print(f"Email: {admin.email}")
        print(f"Role: {admin_role.role_name}")

    except IntegrityError:
        db.rollback()
        print("Could not create admin: Constraint violated")

    except Exception:
        db.rollback()
        raise

    finally:
        db.close()


if __name__ == "__main__":
    create_admin()
        