
import logging

from sqlalchemy.orm import Session

from app.core.security import (
    hash_password,
    verify_password,
    create_access_token,
)
from app.database.models import Organization, User


logger = logging.getLogger(__name__)


def register_user(
    db: Session,
    email: str,
    password: str,
    full_name: str,
    organization_name: str,
) -> User:
    """Register a new organization and its first administrator."""

    existing_user = db.query(User).filter(
        User.email == email
    ).first()

    if existing_user:
        logger.warning(
            "Registration rejected: email already registered"
        )
        raise ValueError("Email already registered")

    existing_organization = db.query(Organization).filter(
        Organization.name == organization_name
    ).first()

    if existing_organization:
        logger.warning(
            "Registration rejected: organization already registered"
        )
        raise ValueError("Organization already registered")

    try:
        organization = Organization(name=organization_name)
        db.add(organization)
        db.flush()

        user = User(
            email=email,
            hashed_password=hash_password(password),
            full_name=full_name,
            role="admin",
            organization_id=organization.id,
        )

        db.add(user)
        db.commit()
        db.refresh(user)

        logger.info(
            "User registration successful: user_id=%s organization_id=%s",
            user.id,
            organization.id,
        )

        return user

    except Exception:
        db.rollback()
        logger.exception("User registration failed due to an unexpected error")
        raise


def authenticate_user(
    db: Session,
    email: str,
    password: str,
) -> str | None:
    """Verify credentials and return an access token."""

    user = db.query(User).filter(
        User.email == email
    ).first()

    if not user:
        logger.warning("Login failed: unknown email")
        return None

    if not verify_password(password, user.hashed_password):
        logger.warning("Login failed: invalid password")
        return None

    logger.info(
        "User login successful: user_id=%s",
        user.id,
    )

    return create_access_token(user.id)
