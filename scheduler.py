#create a scheduler for the crawler to fetch urls from the queue and process them
#queue will be a list of urls to fetch and process and add new urls to the queue as they are discovered
import asyncio

from attrs import define, field
from request_url import fetch
from extract_data import extract_data

#depth = 3
#max_urls = 10

@define
class Scheduler:
    queue: list = field(factory=list)
    visited: set = field(factory=set)

    async def run(self):
        while self.queue:
            url = self.queue.pop(0)
            if url in self.visited:
                continue
            self.visited.add(url)
            try:
                response = await fetch(url)
                data = extract_data(response)
                print(f"Extracted data from {url}: {data}")
                # Add new urls to the queue
                for link in data['links']:
                    if link not in self.visited:
                        self.queue.append(link)
            except Exception as e:
                print(f"Error fetching {url}: {e}")

if __name__ == "__main__":
    initial_urls = [""]  # Starting URL(s)
    scheduler = Scheduler(queue=initial_urls)
    asyncio.run(scheduler.run())