import logging

from fastapi import FastAPI

from routers.report_router import router as report_router


logging.basicConfig(level=logging.INFO)


app = FastAPI(title="Infra AI Report")


app.include_router(report_router)

