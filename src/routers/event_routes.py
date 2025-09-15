from fastapi import APIRouter
from fastapi import Depends, status, HTTPException, Response
from sqlalchemy.orm import Session
from .. import schemas
from ..database import get_db
from ..repository import event_repository

router = APIRouter(prefix="/events", tags=["Event"])


@router.get("/", status_code=status.HTTP_200_OK, response_model=list[schemas.EventResponse])
async def get_events(db: Session = Depends(get_db)):
    return event_repository.get_all_events(db)


@router.post("/", status_code=status.HTTP_201_CREATED, response_model=schemas.Event)
async def post_event(request: schemas.Event, db: Session = Depends(get_db)):
    return event_repository.create_event(request, db)


@router.get("/{event_id}/attendees", status_code=status.HTTP_200_OK, response_model=schemas.EventResponse)
async def get_events(event_id: int, db: Session = Depends(get_db)):
    return event_repository.get_event_with_attendees(event_id, db)


@router.post("/{event_id}/register", status_code=status.HTTP_201_CREATED, response_model=schemas.AttendeeResponse)
async def register_attendee(request: schemas.Attendee, event_id: int, db: Session = Depends(get_db)):
    return event_repository.register_attendee(request, event_id, db)
