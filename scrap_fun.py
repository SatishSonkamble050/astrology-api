# import requests
# from bs4 import BeautifulSoup

# def scrape_linkedin_jobs(keyword="python developer", location="India"):
    
#     url = "https://www.linkedin.com/jobs/search/"
    
#     params = {
#         "keywords": keyword,
#         "location": location,
#     }

#     headers = {
#         "User-Agent": "Mozilla/5.0"
#     }

#     response = requests.get(url, params=params, headers=headers)
#     soup = BeautifulSoup(response.text, "html.parser")

#     jobs = []

#     job_cards = soup.find_all("div", class_="base-card")

#     for job in job_cards:
#         title = job.find("h3", class_="base-search-card__title")
#         company = job.find("h4", class_="base-search-card__subtitle")
#         location = job.find("span", class_="job-search-card__location")
#         link = job.find("a", class_="base-card__full-link")

#         jobs.append({
#             "title": title.text.strip() if title else None,
#             "company": company.text.strip() if company else None,
#             "location": location.text.strip() if location else None,
#             "link": link["href"] if link else None
#         })

#     return jobs