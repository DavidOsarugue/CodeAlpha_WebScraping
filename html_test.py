from bs4 import BeautifulSoup

html = """
<html>
    <body>
        <h1>My First Web Scraper</h1>
        <p>I am learning data analytics.</p>
    </body>
</html>
"""

soup = BeautifulSoup(html, "html.parser")

print(soup.h1.text)
print(soup.p.text)