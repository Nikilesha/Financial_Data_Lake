# Design Decision: Invoice Domain Model

## Decision
Created an `Invoice` domain model using a Python `@dataclass` and defined an `InvoiceRepository` interface using `Protocol`.

## Reason
An invoice holds core data and business rules (such as calculating outstanding balance, tracking payment status, and validating payments). Keeping those together makes the model clear and easy to test.

## Responsibility Separation
- `Invoice`: Invoice attributes and payment/status rules
- `InvoiceRepository`: Storage operations contract (implementation separated from business logic)
- `InvoiceService`: Coordinates multi-step invoice workflows (future step)

## Alternative Rejected
Putting database queries, PDF generation, and invoice business rules inside a single `Invoice` class. That mixes unrelated concerns and makes changes harder to test and maintain.

## SOLID Principles Applied
- **SRP (Single Responsibility Principle):** `Invoice` focuses on invoice data and rules rather than storage or formatting.
- **DIP (Dependency Inversion Principle):** Business logic can depend on the `InvoiceRepository` abstraction instead of a concrete database class.