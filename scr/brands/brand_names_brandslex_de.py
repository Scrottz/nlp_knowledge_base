#!/usr/bin/env python3
from string import ascii_lowercase
import re
from urllib.request import urlopen
import argparse

def main(output: str):
    brands = set()
    for letter in ascii_lowercase:
        url = "https://www.brandslex.de/markenlisten/markenliste-" + letter
        html = urlopen(url).read()
        try:
            decoded = html.decode('utf-8')
            lines = decoded.split("\n")
            for line in lines:
                brand_matches = re.search(r'data-src=".*?" src="" title="(.*?) Logo" alt=".*?">', line)
                if brand_matches:
                    brands.add(brand_matches.group(1))
        except UnicodeDecodeError:
            continue
    with open(output, "w") as fh:
        for brand in sorted(brands):
            fh.write(brand + "\n")


def parse_args():
    parser = argparse.ArgumentParser(description='Brandlex.de Brand Crawler')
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
