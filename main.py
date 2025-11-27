import requests
from bs4 import BeautifulSoup


# 
def get_text_content(url):
    try:
        response = requests.get(url)
        soup = BeautifulSoup(response.text, 'html.parser')

        # for script_or_style in soup["script", "style"]:
        #     script_or_style.extract()
        text = soup.get_text()
        lines = (line.strip() for line in text.splitlines())
        chunks = (phrase.strip() for phrase in lines if phrase.strip())
        text_content = '\n'.join(chunks)
        return text_content

    except requests.exceptions.RequestException as e:
        return f"Error fetching URL: {e}"


while True:
    url = input("Browse a page: ")
    if url == "exit":
        print("Successfully exited")
        break
    content = get_text_content(url)
    print(content)
     




# accept initial user query
# allow user to travel to new one
# if there's a URL on page, then we can allow them to choose that perhaps