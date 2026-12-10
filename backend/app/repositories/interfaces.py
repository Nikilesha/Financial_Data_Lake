from typing import Protocol

from backend.app.models.invoice import Invoice

class InvoiceRepository(Protocol):
    def save(self,invoice:Invoice) -> None:
        ...

    def get_by_id(self,invoice:int) -> Invoice | None:
        ...
        