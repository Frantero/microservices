import asyncio
import httpx



class ClientCatalog:
    def __init__(self, base_url: str):
        self.base_url = base_url

    async def get_product(self, product_id: str):
        respons = httpx.get(f"{self.base_url}/category/{product_id}")
        return respons.json()


# if __name__ == "__main__":
#     async def main():
#         client = ClientCatalog("http://127.0.0.1:8080")
#         print(await client.get_product("d860ce53-3228-4142-bbc5-c9db70f740aa"))

#     asyncio.run(main())



