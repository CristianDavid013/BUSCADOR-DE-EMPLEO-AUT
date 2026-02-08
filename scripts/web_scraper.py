import argparse
import urllib.request
import xml.etree.ElementTree as ET
import html
import re
import datetime

# Constantes de URLs (RSS Feeds)
WWR_RSS_FEEDS = [
    "https://weworkremotely.com/categories/remote-customer-support-jobs.rss",
    "https://weworkremotely.com/categories/remote-programming-jobs.rss"
]

def clean_html(raw_html):
    """Remove HTML tags from description."""
    cleanr = re.compile('<.*?>')
    cleantext = re.sub(cleanr, '', raw_html)
    return html.unescape(cleantext).strip()

def scrape_weworkremotely():
    """Scrapes job listings from WeWorkRemotely RSS feeds."""
    print(f"--- INICIANDO SCRAPING: WeWorkRemotely ---")
    
    all_jobs = []
    
    for url in WWR_RSS_FEEDS:
        print(f"Fetching: {url}...")
        try:
            req = urllib.request.Request(
                url, 
                headers={'User-Agent': 'Mozilla/5.0'}
            )
            with urllib.request.urlopen(req) as response:
                xml_content = response.read()
                
            root = ET.fromstring(xml_content)
            
            # RSS 2.0 uses <channel><item>...</item></channel>
            channel = root.find('channel')
            if channel is None:
                continue
                
            for item in channel.findall('item'):
                title = item.find('title').text
                # Title format often: "Company: Job Title" or just "Job Title"
                # We can try to split if there is a colon, but WWR format varies.
                # Usually: "Role Name"
                
                # Check for <weworkremotely:company_name> or description for company
                # Standard RSS doesn't have company field, usually in description or title
                # WWR RSS title: "Job Title: Company Name" or "Job Title"
                
                # Let's try to parse title "Role: Company"
                job_title = title
                company = "Unknown"
                
                if ":" in title:
                    parts = title.split(":", 1)
                    company = parts[0].strip()
                    job_title = parts[1].strip()
                
                description = item.find('description').text or ""
                clean_desc = clean_html(description)
                
                link = item.find('link').text
                pub_date = item.find('pubDate').text
                
                # Setup rudimentary structure
                job_data = {
                    "id": link, # Unique enough
                    "titulo": job_title,
                    "empresa": company,
                    "modalidad": "Remoto", # Es WeWorkRemotely
                    "idiomas": ["Inglés"], # Asumimos inglés por ser WWR
                    "descripcion": clean_desc[:200] + "...",
                    "url": link,
                    "fecha": pub_date,
                    "match": False # Default, logic in coordinator
                }
                
                all_jobs.append(job_data)
                
        except Exception as e:
            print(f"Error scraping {url}: {e}")
            
    print(f"--- SCRAPING FINALIZADO: {len(all_jobs)} empleos encontrados ---")
    return all_jobs

def main():
    parser = argparse.ArgumentParser(description="Web Scraper Skill (RSS)")
    parser.add_argument('--test', action='store_true', help="Run test scrape")
    args = parser.parse_args()
    
    if args.test:
        jobs = scrape_weworkremotely()
        print(f"First 3 jobs found:")
        for j in jobs[:3]:
            print(j)

if __name__ == "__main__":
    main()
