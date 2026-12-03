from dataclasses import dataclass, field
from uuid import uuid4


@dataclass
class User:
    first_name: str = "Test"
    last_name: str = "Tester"
    address_street: str = "1 Test Street"
    address_city: str = "Testville"
    address_state: str = "TS"
    zip_code: str = "00000"
    phone_number: str = "555-0100"
    ssn: str = "123-45-6789"
    # Unique per instance: ParaBank is a shared site, so a duplicate username would block registration.
    username: str = field(default_factory=lambda: f"qa_{uuid4().hex[:8]}")
    password: str = "Test-Pass-123!"