#!/usr/bin/env python3
from urllib.request import urlopen, Request
from bs4 import BeautifulSoup
import re
import argparse

def main(url: str, output:str):
    url = "http://www.gesetze-im-internet.de/stgb/BJNR001270871.html"
    # url = "http://www.gesetze-im-internet.de/stvo_2013/BJNR036710013.html"
    # url = "http://www.gesetze-im-internet.de/schaumwzwstv_2010/BJNR330200009.html"
    req = Request(url, headers={'User-Agent': 'Mozilla/5.0'})
    site_html = urlopen(req).read()
    soup = BeautifulSoup(site_html, features='html.parser')
    soup = BeautifulSoup(str(soup).replace("</dt>", ' '), features="html.parser")
    soup = BeautifulSoup(str(soup).replace("<dt>", '\n'), features="html.parser")
    soup = BeautifulSoup(str(soup).replace("</dl>", ' '), features="html.parser")
    entry_list = soup.find_all("div", class_="jnnorm")
    final_text = ""
    for entry in entry_list:
        header_list_all = entry.find_all("h3")
        header_list = [word.text.strip() for word in header_list_all]
        content_list = entry.find_all(class_="jurAbsatz")
        header = " ".join(header_list)
        header = re.sub(r'Inhaltsübersicht', '', header)
        if header:
            final_text += header + "\n"
        for content in content_list:
            if not re.search(r'span class="jnenbez"', str(content))\
                    and not re.search(r'tbody valign="top"', str(content.parent))\
                    and not re.search(r'<pre>', str(content))\
                    and not re.search(r'\+\+\+', str(content)):
                final_text += content.text + "\n"
    with open(output, "w") as fh:
        final_text = re.sub(r' ', ' ', final_text)
        fh.write(final_text)


def parse_args():
    parser = argparse.ArgumentParser(description='gesetze-im-internet.de Downloader and Scraper')
    parser.add_argument('-u', '--url',
                        type=str,
                        required=False,
                        help='url to html version with law texts',
                        )
    parser.add_argument('-o', '--output',
                        type=str,
                        required=True,
                        help='Path to the output file',
                        )
    arguments = parser.parse_args()
    return arguments

if __name__ == '__main__':
    args = parse_args()
    main(url=args.url, output=args.output)
