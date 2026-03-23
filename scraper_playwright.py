from playwright.sync_api import sync_playwright

def scrape_jobs_playwright():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()

        page.goto("https://www.linkedin.com/jobs/search/?keywords=python&location=India")

        page.wait_for_timeout(5000)

        jobs = page.query_selector_all(".base-card")

        data = []
        print("JOB :", jobs)

        for job in jobs:
            title = job.query_selector(".base-search-card__title")
            company = job.query_selector(".base-search-card__subtitle")
            link_el = job.query_selector("a.base-card__full-link")
            link = link_el.get_attribute("href") if link_el else None

            data.append({
                "title": title.inner_text() if title else None,
                "company": company.inner_text() if company else None,
                "link" : link
                
            })

        browser.close()
        return data
    


# https://www.linkedin.com/jobs/search-results/?currentJobId=4386168193&keywords=software%20engineer%20hiring&origin=JOB_SEARCH_PAGE_JOB_FILTER&referralSearchId=2XARGVZwg0YYyV0Grl24Rg%3D%3D&geoId=105214831&distance=49&f_TPR=r86400&f_SAL=f_SA_id_225001%3A272001%24f_SA_id_226001%3A272015