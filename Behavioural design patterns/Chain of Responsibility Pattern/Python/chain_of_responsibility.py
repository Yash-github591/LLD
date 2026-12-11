"""
Chain of Responsibility Pattern is a behavioral design pattern that allows an object 
to send a command without knowing which object will handle the request. 

Instead, the request is passed along a chain of potential handlers until one of them 
handles it.

The main idea behind this pattern is to decouple the sender of a request from its 
receiver, allowing multiple objects to handle the request without the sender needing 
to know which object will handle it. 

This pattern has two main components: 
1. Handler: This is an abstract class that defines a method for handling requests and 
   a reference to the next handler in the chain.
2. Concrete Handler: This is a class that implements the Handler interface and provides 
    a specific implementation for handling requests. If the handler cannot handle 
    the request, it passes it to the next handler in the chain.


In this example, we will implement a simple chain of responsibility pattern where we have three handlers: 
1. TechnicalSupportHandler: This handler will handle technical support requests.
2. BillingSupportHandler: This handler will handle billing support requests.
3. GeneralSupportHandler: This handler will handle general support requests.
4. DeliverySupportHandler: This handler will handle delivery support requests.
"""

from __future__ import annotations
from abc import ABC, abstractmethod
from typing import override


# Abstract Handler: SupportHandler
class SupportHandler(ABC):
    def __init__(self) -> None:
        self.next_handler: SupportHandler | None = None

    @abstractmethod
    def handle_request(self, request: str) -> None:
        pass

    def set_next_handler(self, next_handler: SupportHandler | None) -> None:
        self.next_handler = next_handler


# Concrete Handler: TechnicalSupportHandler
class TechnicalSupportHandler(SupportHandler):
    @override
    def handle_request(self, request: str) -> None:
        if request == "technical":
            print("Technical Support Handler is handling the request.")
        elif self.next_handler is not None:
            self.next_handler.handle_request(request)
        else:
            print("No handler available for the request.")


# Concrete Handler: BillingSupportHandler
class BillingSupportHandler(SupportHandler):
    @override
    def handle_request(self, request: str) -> None:
        if request == "billing":
            print("Billing Support Handler is handling the request.")
        elif self.next_handler is not None:
            self.next_handler.handle_request(request)
        else:
            print("No handler available for the request.")


# Concrete Handler: GeneralSupportHandler
class GeneralSupportHandler(SupportHandler):
    @override
    def handle_request(self, request: str) -> None:
        if request == "general":
            print("General Support Handler is handling the request.")
        elif self.next_handler is not None:
            self.next_handler.handle_request(request)
        else:
            print("No handler available for the request.")


# Concrete Handler: DeliverySupportHandler
class DeliverySupportHandler(SupportHandler):
    @override
    def handle_request(self, request: str) -> None:
        if request == "delivery":
            print("Delivery Support Handler is handling the request.")
        elif self.next_handler is not None:
            self.next_handler.handle_request(request)
        else:
            print("No handler available for the request.")


def main() -> None:
    # Create handlers
    technical_handler = TechnicalSupportHandler()
    billing_handler = BillingSupportHandler()
    general_handler = GeneralSupportHandler()
    delivery_handler = DeliverySupportHandler()

    # Set up the chain of responsibility
    technical_handler.set_next_handler(billing_handler)
    billing_handler.set_next_handler(general_handler)
    general_handler.set_next_handler(delivery_handler)

    # Send requests
    for request in ("technical", "billing", "general", "delivery", "unknown"):
        technical_handler.handle_request(request)


if __name__ == "__main__":
    main()

