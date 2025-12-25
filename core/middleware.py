import uuid
import threading
from typing import Callable
from django.http import HttpRequest, HttpResponse

# Thread-local storage for request ID
_thread_locals = threading.local()

def get_request_id() -> str | None:
    return getattr(_thread_locals, "request_id", None)

class RequestIdMiddleware:
    def __init__(self, get_response: Callable[[HttpRequest], HttpResponse]):
        self.get_response = get_response

    def __call__(self, request: HttpRequest) -> HttpResponse:
        request_id = request.headers.get("X-Request-ID") or str(uuid.uuid4())
        _thread_locals.request_id = request_id

        # Also attach to request object for convenience
        request.request_id = request_id # type: ignore

        response = self.get_response(request)

        # Add the request ID to the response headers
        response["X-Request-ID"] = request_id

        # Clean up
        try:
            del _thread_locals.request_id
        except AttributeError:
            pass

        return response
