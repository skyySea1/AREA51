from fastapi import FastAPI

from helpers import cors, log, rate_limiter, router

# log
log.setup()

# app
app = FastAPI()
rate_limiter.setup(app)
cors.setup(app)

# routes
router.setup(app)
