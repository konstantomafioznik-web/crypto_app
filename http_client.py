from aiohttp import ClientSession
from requests import session


#'b54bcf4d-1bca-4e8e-9a24-22ff2c3d462c'
class HTTPClient:
    def __init__(self, base_url : str, api_key: str):
        self._session = ClientSession(
            base_url=base_url,
            headers = { 'X-CMC_PRO_API_KEY': api_key
        })

class CMCHTTPClient(HTTPClient):
    async def get_listings(self):
        async with self._session.get("/v1/cryptocurrency/listings/latest") as resp:
            result = await resp.json()
            return result["data"]

    async def get_currency(self, currency_id: int):
        async with self._session.get("/v2/cryptocurrency/quotes/latest", params={"id": currency_id}) as resp:
            result = await resp.json()
            return result["data"][str(currency_id)]