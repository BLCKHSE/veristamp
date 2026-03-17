from starlette.middleware.base import BaseHTTPMiddleware, RequestResponseEndpoint
from starlette.requests import Request
from starlette.responses import Response

from log import logger


class LoggerMiddleware(BaseHTTPMiddleware):

    async def dispatch(self, request: Request, call_next: RequestResponseEndpoint) -> Response:

        logger.info(f'[REQ]{request.method}-{request.url.path}')
        response: Response = await call_next(request)
        logger.info(f'[RES]{response.status_code}')

        return response
