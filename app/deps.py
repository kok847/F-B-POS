from fastapi import Depends
from .db import SessionLocal
from .unit_of_work import UnitOfWork
from .services import POSService


def get_uow():
    uow = UnitOfWork(SessionLocal)
    try:
        yield uow
    finally:
        # if not used in context manager, ensure session closed
        if getattr(uow, "session", None):
            uow.session.close()


def get_pos_service(uow: UnitOfWork = Depends(get_uow)):
    # Provide a POSService bound to the UoW's session for a single request
    # Use the UnitOfWork as context in endpoint when modification is needed.
    if uow.session is None:
        # not entered yet; create ephemeral session
        uow.session = SessionLocal()
    return POSService(uow.session)
