from fastapi import status
from fastapi.encoders import jsonable_encoder
from fastapi.responses import JSONResponse

HTTP_500_INTERNAL_SERVER_ERROR = status.HTTP_500_INTERNAL_SERVER_ERROR

def create_error_response(message: str, status_code: int = HTTP_500_INTERNAL_SERVER_ERROR) -> JSONResponse:
    """Utility to create a standardized error response."""
    content = {"error": message}
    return JSONResponse(status_code=status_code, content=jsonable_encoder(content))


HTTP_200_OK = status.HTTP_200_OK
SUCCESS_RESPONSE = "Successful request."

def encode_json_response(data: dict, code: int = HTTP_200_OK, message: str = SUCCESS_RESPONSE) -> JSONResponse:
    """Utility to create a JSON response with proper encoding."""
    response_data = {
        "data": data,
        "message": message
    }
    return JSONResponse(status_code=code, content=jsonable_encoder(response_data))
