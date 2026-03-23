# from scrap_fun import scrape_linkedin_jobs
# from scraper_playwright import scrape_jobs_playwright

from fastapi import FastAPI
from routes.kundli import router

app = FastAPI()

# jobs = scrape_linkedin_jobs()

# jobs = scrape_jobs_playwright()

# for job in jobs[:10]:
    # print(job)


app.include_router(router)