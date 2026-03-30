from bs4 import BeautifulSoup

def extract_data(response):
    soup = BeautifulSoup(response, 'html.parser')
    data = {}
    # Extract relevant data from the soup object and append to the data list
    #title, text , etc. can be extracted based on the structure of the HTML
    data['title'] = soup.title.string if soup.title else 'No title found'
    #get text content of the page in a structured format, like paragraphs or sections
    data['text'] = '\n'.join([p.get_text() for p in soup.find_all('p')])
    #get all links from the page
    data['links'] = [a['href'] for a in soup.find_all('a', href=True)]
    return data
