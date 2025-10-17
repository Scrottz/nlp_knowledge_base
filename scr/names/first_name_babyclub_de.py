#!/usr/bin/env python3
from urllib.request import urlopen
import re
import argparse

def main(output: str):
    root_urls = ['https://www.babyclub.de/vornamen/vornamencharts/total.jungen.1.html',
                 'https://www.babyclub.de/vornamen/vornamencharts/total.maedchen.1.html']

    names = set()
    for url in root_urls:
        next_url = url
        while next_url:
            nachnamen_html = urlopen(next_url).read()
            decoded = nachnamen_html.decode('utf-8')
            lines = decoded.split("\n")
            next_url = False
            for line in lines:
                next_url_matches = re.search(r'<li class="next"><a href="(.*?)">Weiter</a></li>', line)
                if next_url_matches:
                    next_url = next_url_matches.group(1)
                    print(next_url)
                name_matches = re.search(r'<a href=".*?" class="name-link">(.*?)</a>', line)
                if name_matches:
                    names.add(name_matches.group(1))
    with open(output, "w") as fh:
        for name in sorted(names):
            fh.write(name + "\n")


def parse_args():
    parser = argparse.ArgumentParser(description='babyclub.de First Name Crawler')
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
