#!/usr/bin/env python3
from string import ascii_uppercase
from urllib.request import Request, urlopen
import re
import argparse


def main(output: str):
    first_names = set()
    next_url = ""
    for letter in ascii_uppercase:
        print(letter)
        start_req = Request("https://www.vorname.com/vornamen," + letter + ".html", headers={'User-Agent': 'Mozilla/5.0'})
        start_html = urlopen(start_req).read()
        start_html = start_html.decode('utf-8')
        lines = start_html.split("\n")
        for line in lines:
            start_html_names_matches = re.search(r'<td class="name"><a href=".*?" class=".*?-text">(.*?)</a></td>', line)
            if start_html_names_matches:
                first_names.add(start_html_names_matches.group(1))
            next_url_matches = re.search(r'<div class="next"><a href="vornamen(.*?)" class="pager-next ">weiter</a></div>', line)
            if next_url_matches:
                next_url = 'https://www.vorname.com/vornamen' + next_url_matches.group(1)

        while next_url:
            start_req = Request(next_url, headers={'User-Agent': 'Mozilla/5.0'})
            next_html = urlopen(start_req).read()
            next_html = next_html.decode('utf-8')
            next_url = False
            lines = next_html.split("\n")
            for line in lines:
                next_html_names_matches = re.search(r'<td class="name"><a href=".*?" class=".*?-text">(.*?)</a></td>',
                                                    line)
                if next_html_names_matches:
                    first_names.add(next_html_names_matches.group(1))
                next_url_matches = re.search(r'<div class="next"><a href="vornamen(.*?)" class="pager-next ">weiter</a></div>', line)
                if next_url_matches:
                    next_url = 'https://www.vorname.com/vornamen' + next_url_matches.group(1)

    with open(output, "w") as fh:
        for name in sorted(first_names):
            fh.write(name + "\n")


def parse_args():
    parser = argparse.ArgumentParser(description='Vorname.com First Name Crawler')
    parser.add_argument('-o', '--output',
                        type=str,
                        required=True,
                        help='Path to the output file',
                        )
    arguments = parser.parse_args()
    return arguments


if __name__ == '__main__':
    args = parse_args()
    main(output=args.output)
