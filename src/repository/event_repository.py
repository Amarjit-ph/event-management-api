from fastapi import APIRouter, Depends, HTTPException, status, Response
from sqlalchemy.orm import Session
from .. import models, schemas


def get_all_events(db: Session):
    events = db.query(models.Event).all()
    if not events:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="No Event found"
        )
    return events


def create_event(request: schemas.Event, db: Session):
    new_event = models.Event(
        name=request.name,
        location=request.location,
        description=request.description,
        start_time=request.start_time,
        end_time=request.end_time,
        max_attendees=request.max_attendees,
    )
    db.add(new_event)
    db.commit()
    db.refresh(new_event)
    return new_event


def get_event_with_attendees(event_id: int, db: Session):
    # Get event with its attendees
    event = db.query(models.Event).filter(models.Event.id == event_id).first()
    if not event:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Event with id {event_id} not found"
        )
    return event


def register_attendee(request: schemas.Attendee, event_id: int, db: Session):
    # Fetch the event
    event = db.query(models.Event).filter(models.Event.id == event_id).first()
    if not event:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Event with id {event_id} not found"
        )

    # Check if max_attendees reached
    current_count = db.query(models.Attendee).filter(
        models.Attendee.event_id == event_id).count()
    if current_count >= event.max_attendees:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Event is full. Cannot register more attendees."
        )

    # Check if attendee email already registered for this event
    existing_attendee = db.query(models.Attendee).filter(
        models.Attendee.event_id == event_id,
        models.Attendee.email == request.email
    ).first()
    if existing_attendee:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Attendee with this email is already registered for this event."
        )

    # Register the attendee
    new_attendee = models.Attendee(
        name=request.name,
        email=request.email,
        event_id=event_id
    )
    db.add(new_attendee)
    db.commit()
    db.refresh(new_attendee)

    return new_attendee
