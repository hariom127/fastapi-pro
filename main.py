from fastapi import FastAPI, Request
import time
app = FastAPI()



@app.middleware("http")
async def my_middleware(request: Request, call_next):
    print("Got the request ::-"+ str(request.url))
    start_time = time.perf_counter()
    response = await call_next(request)
    process_time = time.perf_counter() - start_time

    response.headers["X-Process-Time"] = str(process_time)

    print(f'{request.url.path} ==> {response.headers["X-Process-Time"]}')
    return response





@app.get("/main")
async def main():
    return {"Hello": "World"}