from tender.support import MimeType
from tender.gemtext import Gemtext
from typing import Optional
import asyncio


class Response:
    def __init__(
        self,
        status: int,
        body: Optional[bytes] = None,
        mime_type: Optional[MimeType] = None,
        gemtext: Optional[Gemtext] = None,
        prompt: Optional[str] = None,
        url: Optional[str] = None,
        error_msg: Optional[str] = None
    ):
        self.status = status
        self.body = body
        self.mime_type = mime_type
        self.gemtext = gemtext
        self.prompt = prompt
        self.url = url
        self.error_msg = error_msg

    @staticmethod
    async def create(reader: asyncio.StreamReader) -> Response:
        try:
            status = (await reader.readuntil(b' '))[:-1]
        except (asyncio.IncompleteReadError, asyncio.LimitOverrunError):
            raise ValueError('Incomplete status') from None

        try:
            if len(status) != 2:
                raise ValueError

            status = int(status.decode())
        except ValueError:
            raise ValueError(f'Malformed status: {status}') from None

        match status // 10:
            case 1: # Input
                try:
                    prompt = await reader.readuntil(b'\r\n')
                except (asyncio.IncompleteReadError, asyncio.LimitOverrunError):
                    raise ValueError('No prompt received') from None

                return Response(status, prompt=prompt[:-2].decode(errors='replace'))
            case 2: # Success
                try:
                    mime_type = await reader.readuntil(b'\r\n')
                except asyncio.IncompleteReadError:
                    mime_type = None
                except asyncio.LimitOverrunError:
                    raise ValueError('MIME too long') from None

                mime_type = Response.parse_mime_type(mime_type[:-2] if mime_type else None)

                body = (await reader.read()) or b''
                gemtext = None

                if body and mime_type.media_type == 'text/gemini':
                    try:
                        body_decoded = body.decode(mime_type.parameters.get('charset', 'utf-8'), errors='replace')
                    except LookupError:
                        body_decoded = body.decode('utf-8', errors='replace')

                    gemtext = Gemtext.create(
                        body_decoded,
                        mime_type.parameters.get('lang')
                    )

                return Response(status, mime_type=mime_type, body=body, gemtext=gemtext)
            case 3: # Redirect
                try:
                    url = await reader.readuntil(b'\r\n')
                except (asyncio.IncompleteReadError, asyncio.LimitOverrunError):
                    raise ValueError('No url received') from None

                return Response(status, url=url[:-2].decode(errors='replace'))
            case 4 | 5 | 6:  # Temporary failure, permanent failure, auth
                try:
                    error_msg = await reader.readuntil(b'\r\n')
                except asyncio.IncompleteReadError as e:
                    error_msg = e.partial
                except asyncio.LimitOverrunError:
                    raise ValueError('Error message too long') from None

                return Response(
                    status,
                    error_msg=error_msg.removesuffix(b'\r\n').decode(errors='replace') if error_msg else None
                )
            case _:
                raise ValueError(f'Invalid response status: {status}')

    def is_failure(self) -> bool:
        return self.is_permfail() or self.is_tempfail()

    def is_input(self) -> bool:
        return 10 <= self.status <= 19

    def is_success(self) -> bool:
        return 20 <= self.status <= 29

    def is_redirect(self) -> bool:
        return 30 <= self.status <= 39

    def is_tempfail(self) -> bool:
        return 40 <= self.status <= 49

    def is_permfail(self) -> bool:
        return 50 <= self.status <= 59

    def is_auth(self) -> bool:
        return 60 <= self.status <= 69

    @staticmethod
    def parse_mime_type(mime_type: Optional[bytes]) -> MimeType:
        if not mime_type:
            return MimeType('text/gemini', {'charset': 'utf-8'})

        mime_type = mime_type.lower().decode(errors='replace').replace(' ', '')

        if ';' in mime_type:
            mime_type, raw_params = mime_type.split(';', maxsplit=1)

            param_items = [
                raw_param.split('=', 1) for raw_param in raw_params.split(';') if '=' in raw_param
            ]

            params = {
                param[0]: param[1] for param in param_items
            }

            return MimeType(mime_type, params)
        else:
            return MimeType(mime_type, {})
