from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session

import models
import schemas
import crud

from database import engine, get_db

models.Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Complaint Management System API"
)
@app.get("/")
def home():
    return {"message": "Complaint Management System API"}
@app.post("/users", response_model=schemas.UserResponse)
def create_user(user: schemas.UserCreate, db: Session = Depends(get_db)):
    return crud.create_user(db, user)
@app.get("/users", response_model=list[schemas.UserResponse])
def get_users(db: Session = Depends(get_db)):
    return crud.get_all_users(db)

@app.get("/users/{user_id}", response_model=schemas.UserResponse)
def get_user(user_id: int, db: Session = Depends(get_db)):
    user = crud.get_user_by_id(db, user_id)

    if not user:
        raise HTTPException(status_code=404, detail="User Not Found")

    return user


@app.put("/users/{user_id}", response_model=schemas.UserResponse)
def update_user(user_id: int,
                user: schemas.UserUpdate,
                db: Session = Depends(get_db)):

    updated_user = crud.update_user(db, user_id, user)

    if not updated_user:
        raise HTTPException(status_code=404, detail="User Not Found")

    return updated_user


@app.delete("/users/{user_id}")
def delete_user(user_id: int,
                db: Session = Depends(get_db)):

    deleted_user = crud.delete_user(db, user_id)

    if not deleted_user:
        raise HTTPException(status_code=404, detail="User Not Found")

    return {"message": "User Deleted Successfully"}

@app.post("/complaints", response_model=schemas.ComplaintResponse)
def create_complaint(
    complaint: schemas.ComplaintCreate,
    db: Session = Depends(get_db)
):
    return crud.create_complaint(db, complaint)


@app.get("/complaints", response_model=list[schemas.ComplaintResponse])
def get_complaints(db: Session = Depends(get_db)):
    return crud.get_all_complaints(db)


@app.get("/complaints/{complaint_id}", response_model=schemas.ComplaintResponse)
def get_complaint(
    complaint_id: int,
    db: Session = Depends(get_db)
):
    complaint = crud.get_complaint_by_id(db, complaint_id)

    if not complaint:
        raise HTTPException(
            status_code=404,
            detail="Complaint Not Found"
        )

    return complaint


@app.put("/complaints/{complaint_id}", response_model=schemas.ComplaintResponse)
def update_complaint(
    complaint_id: int,
    complaint: schemas.ComplaintUpdate,
    db: Session = Depends(get_db)
):
    updated_complaint = crud.update_complaint(
        db,
        complaint_id,
        complaint
    )

    if not updated_complaint:
        raise HTTPException(
            status_code=404,
            detail="Complaint Not Found"
        )

    return updated_complaint


@app.patch("/complaints/{complaint_id}/status",
           response_model=schemas.ComplaintResponse)
def update_complaint_status(
    complaint_id: int,
    complaint_status: schemas.ComplaintStatusUpdate,
    db: Session = Depends(get_db)
):
    complaint = crud.update_complaint_status(
        db,
        complaint_id,
        complaint_status.status
    )

    if not complaint:
        raise HTTPException(
            status_code=404,
            detail="Complaint Not Found"
        )

    return complaint


@app.delete("/complaints/{complaint_id}")
def delete_complaint(
    complaint_id: int,
    db: Session = Depends(get_db)
):
    complaint = crud.delete_complaint(db, complaint_id)

    if not complaint:
        raise HTTPException(
            status_code=404,
            detail="Complaint Not Found"
        )

    return {"message": "Complaint Deleted Successfully"}

@app.post("/complaint-updates",
          response_model=schemas.ComplaintUpdateResponse)
def add_complaint_update(
    complaint_update: schemas.ComplaintUpdateCreate,
    db: Session = Depends(get_db)
):
    return crud.create_complaint_update(db, complaint_update)


@app.get("/complaint-updates/{complaint_id}",
         response_model=list[schemas.ComplaintUpdateResponse])
def get_complaint_history(
    complaint_id: int,
    db: Session = Depends(get_db)
):
    return crud.get_complaint_history(db, complaint_id)


@app.put("/complaint-updates/{update_id}",
         response_model=schemas.ComplaintUpdateResponse)
def update_complaint_comment(
    update_id: int,
    complaint_update: schemas.ComplaintUpdateEdit,
    db: Session = Depends(get_db)
):
    updated = crud.update_complaint_comment(
        db,
        update_id,
        complaint_update
    )

    if not updated:
        raise HTTPException(
            status_code=404,
            detail="Complaint Update Not Found"
        )

    return updated


@app.delete("/complaint-updates/{update_id}")
def delete_complaint_update(
    update_id: int,
    db: Session = Depends(get_db)
):
    deleted = crud.delete_complaint_update(db, update_id)

    if not deleted:
        raise HTTPException(
            status_code=404,
            detail="Complaint Update Not Found"
        )

    return {"message": "Complaint Update Deleted Successfully"}