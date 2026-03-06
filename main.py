from fastapi import FastAPI


from backend.http_client import CMCHTTPClient
from src.config import settings
from src.http_client import CMCHTTPClient

app = FastAPI()

cmc_client = CMCHTTPClient(base_url="https://pro-api.coinmarketcap.com", api_key=settings.CMC_API_KEY)

@app.get("/cryptocurrencies")
async def get_cryptocurrencies():
    ...

@app.get("/cryptocurrencies/{currency_id}")
async def get_cryptocurrency(currency_id: int):
    ...








