
from app.database.session import SessionLocal
from app.database.models import Organization, User, Conversation

db = SessionLocal()

try:
    organization = Organization(name="Acme Test Company")
    db.add(organization)
    db.flush()

    user = User(
        email="test@acme.example",
        hashed_password="temporary_test_hash",
        full_name="Test Employee",
        organization_id=organization.id,
    )
    db.add(user)
    db.flush()

    conversation = Conversation(
        title="My first test conversation",
        user_id=user.id,
    )
    db.add(conversation)

    db.commit()

    print("Organization:", user.organization.name)
    print("User:", conversation.user.full_name)
    print("Conversation:", conversation.title)

except Exception:
    db.rollback()
    raise

finally:
    db.close()
