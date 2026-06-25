from sqlalchemy.orm import Session
import models
import schemas
def create_user(db: Session, user: schemas.UserCreate):
    db_user = models.User(
        name=user.name,
        email=user.email,
        phone=user.phone,
        role=user.role
    )
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user
def get_all_users(db: Session):
    return db.query(models.User).all()
def get_user_by_id(db: Session, user_id: int):
    return db.query(models.User).filter(models.User.id == user_id).first()
def update_user(db: Session, user_id: int, user: schemas.UserUpdate):
    db_user = db.query(models.User).filter(models.User.id == user_id).first()
    if db_user:
        db_user.name = user.name
        db_user.email = user.email
        db_user.phone = user.phone
        db_user.role = user.role
        db.commit()
        db.refresh(db_user)
    return db_user
def delete_user(db: Session, user_id: int):
    db_user = db.query(models.User).filter(models.User.id == user_id).first()

    if db_user:
        db.delete(db_user)
        db.commit()

    return db_user
def create_complaint(db: Session, complaint: schemas.ComplaintCreate):
    db_complaint = models.Complaint(
        user_id=complaint.user_id,
        title=complaint.title,
        description=complaint.description,
        status=complaint.status
    )

    db.add(db_complaint)
    db.commit()
    db.refresh(db_complaint)
    return db_complaint
def get_all_complaints(db: Session):
    return db.query(models.Complaint).all()
def get_complaint_by_id(db: Session, complaint_id: int):
    return db.query(models.Complaint).filter(
        models.Complaint.id == complaint_id
    ).first()
def update_complaint(db: Session, complaint_id: int, complaint: schemas.ComplaintUpdate):
    db_complaint = db.query(models.Complaint).filter(
        models.Complaint.id == complaint_id
    ).first()

    if db_complaint:
        db_complaint.user_id = complaint.user_id
        db_complaint.title = complaint.title
        db_complaint.description = complaint.description
        db_complaint.status = complaint.status

        db.commit()
        db.refresh(db_complaint)

    return db_complaint
def update_complaint_status(db: Session, complaint_id: int, status: str):
    db_complaint = db.query(models.Complaint).filter(
        models.Complaint.id == complaint_id
    ).first()

    if db_complaint:
        db_complaint.status = status
        db.commit()
        db.refresh(db_complaint)

    return db_complaint
def delete_complaint(db: Session, complaint_id: int):
    db_complaint = db.query(models.Complaint).filter(
        models.Complaint.id == complaint_id
    ).first()

    if db_complaint:
        db.delete(db_complaint)
        db.commit()

    return db_complaint
def create_complaint_update(db: Session, complaint_update: schemas.ComplaintUpdateCreate):
    db_update = models.ComplaintUpdate(
        complaint_id=complaint_update.complaint_id,
        comments=complaint_update.comments,
        updated_by=complaint_update.updated_by
    )

    db.add(db_update)
    db.commit()
    db.refresh(db_update)
    return db_update


def get_complaint_history(db: Session, complaint_id: int):
    return db.query(models.ComplaintUpdate).filter(
        models.ComplaintUpdate.complaint_id == complaint_id
    ).all()


def update_complaint_comment(db: Session, update_id: int, complaint_update: schemas.ComplaintUpdateEdit):
    db_update = db.query(models.ComplaintUpdate).filter(
        models.ComplaintUpdate.id == update_id
    ).first()

    if db_update:
        db_update.comments = complaint_update.comments
        db.commit()
        db.refresh(db_update)

    return db_update


def delete_complaint_update(db: Session, update_id: int):
    db_update = db.query(models.ComplaintUpdate).filter(
        models.ComplaintUpdate.id == update_id
    ).first()

    if db_update:
        db.delete(db_update)
        db.commit()

    return db_update