#!/usr/bin/env python3
from urllib.request import urlopen, Request
import re
import html
import argparse


def main(output: str):
    brands = set()
    req = Request("https://www.locally.com/brands", headers={'User-Agent': 'Mozilla/5.0'})
    site_html = urlopen(req).read()
    site_html = site_html.decode('utf-8')
    lines = site_html.split("\n")
    for line in lines:
        brands_matches = re.search(r'class="brand-thumb" title="(.*?)">', line)
        if brands_matches:
            brand = brands_matches.group(1)
            brand = html.unescape(brand)
            brands.add(brand)

    with open(output, "w") as fh:
        for brand in sorted(brands):
            fh.write(brand + "\n")


def parse_args():
    parser = argparse.ArgumentParser(description='Locally.com Brand Crawler')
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
