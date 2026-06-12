class UnitOfWork:
    """Simple UnitOfWork that manages a SQLAlchemy session + transaction.

    Usage:
        with UnitOfWork(SessionLocal) as uow:
            # use uow.session
            # commit on success, rollback on exception
    """

    def __init__(self, session_factory):
        self._session_factory = session_factory
        self.session = None
        self._transaction = None

    def __enter__(self):
        self.session = self._session_factory()
        self._transaction = self.session.begin()
        return self

    def __exit__(self, exc_type, exc, tb):
        try:
            if exc_type:
                # rollback on error
                self._transaction.rollback()
            else:
                # commit when no exception
                self._transaction.commit()
        finally:
            self.session.close()
