from pydantic import BaseModel
from datetime import datetime


class Event(BaseModel):
    name: str
    location: str
    description: str
    start_time: datetime
    end_time: datetime
    max_attendees: int


class Attendee(BaseModel):
    name: str
    email: str


class EventResponse(BaseModel):
    id: int
    name: str
    location: str
    description: str
    start_time: datetime
    end_time: datetime
    max_attendees: int
    attendees: list[Attendee] = []

    class Config:
        orm_mode = True


class AttendeeResponse(BaseModel):
    name: str
    email: str
    event_id: int
