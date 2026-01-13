import requests
from bs4 import BeautifulSoup
import json
import os


url = "https://doc.sis.columbia.edu/subj/COMS/_Fall2026.html"#"https://doc.sis.columbia.edu/subj/COMS/_Spring2026.html"

resp = requests.get(url)
html = resp.text


soup = BeautifulSoup(html, "html.parser")

courses = []
current_course = None


table = soup.find("table", class_="course-listing")
if not table:
    print("Error: Could not find course-listing table!")
    exit(1)

for row in table.find_all("tr"):
    
    th = row.find("th")
    if th:

        text = th.get_text(separator=" ", strip=True)
        import re
        match = re.search(r'([A-Z]+\d+)', text)
        if match:
            current_course = {
                "course_code": "COMS " + match.group(1),
                "title": text.split(match.group(1))[-1].strip() if match else text,
                "sections": []
            }
            courses.append(current_course)
        continue
    
    details_div = row.find("div", class_="course-details")
    if details_div and current_course:
        section_info = {}
        
        section_link = row.find("a")
        if section_link:
            section_info["section"] = section_link.get_text(strip=True)
        
        dl = details_div.find("dl")
        if dl:
            dts = dl.find_all("dt")
            dds = dl.find_all("dd")
            for dt, dd in zip(dts, dds):
                key = dt.get_text(strip=True).rstrip(":")
                value = dd.get_text(strip=True)
                
                if key == "Call Number":
                    section_info["call_number"] = value
                elif key == "Points":
                    section_info["points"] = value
                elif key == "Day/Time":
                    section_info["schedule"] = value
                elif key == "Location":
                    section_info["location"] = value
                elif key == "Instructor":
                    section_info["instructor"] = value
                elif key == "Enrollment":
                    section_info["enrollment"] = value
        
        current_course["sections"].append(section_info)


os.makedirs("data", exist_ok=True)
with open("data/coms_fall2026.json", "w", encoding="utf-8") as f:
    json.dump(courses, f, indent=2, ensure_ascii=False)

print(f"Saved {len(courses)} courses to JSON")
