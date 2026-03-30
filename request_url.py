#fetch data from url using aiohttp and certifi for SSL verification
import aiohttp
import certifi
import ssl

async def fetch(url):
    ssl_context = ssl.create_default_context(cafile=certifi.where())
    headers = {
        'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36',
        'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8',
        'Accept-Language': 'en-US,en;q=0.5',
        'Accept-Encoding': 'gzip, deflate',
        'Connection': 'keep-alive',
        'Upgrade-Insecure-Requests': '1'
    }
    async with aiohttp.ClientSession() as session:
        async with session.get(url, ssl=ssl_context, headers=headers, timeout=aiohttp.ClientTimeout(total=30)) as response:
            response.raise_for_status()  # Raise an exception for HTTP errors
            return await response.text()

