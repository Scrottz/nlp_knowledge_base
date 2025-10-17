#!/usr/bin/env python3
# Scraper works on OSM Files downloaded from https://download.geofabrik.de/europe/germany.html
import os
import re
from progress.bar import IncrementalBar
import html
import argparse


def main(osm_file_root: str, cities_out: str, streets_out: str):
    streets = set()
    cities = set()
    files = os.listdir(osm_file_root)
    bar = IncrementalBar('Scraping', max=len(files))
    for file in os.listdir(osm_file_root):
        filepath = os.path.join(osm_file_root, file)
        bar.next()
        with open(filepath, "r") as fh:
            for line in fh:
                line = line.strip()
                street_matches = re.search(r'<tag k="addr:street" v="(.*?)"/>', line)
                if street_matches:
                    street = street_matches.group(1)
                    street = html.unescape(street)
                    streets.add(street)
                city_matches = re.search(r'<tag k="addr:city" v="(.*?)"/>', line)
                if city_matches:
                    city = city_matches.group(1)
                    city = html.unescape(city)
                    cities.add(city)
                suburb_matches = re.search(r'<tag k="addr:suburb" v="(.*?)"/>', line)
                if suburb_matches:
                    suburb = suburb_matches.group(1)
                    suburb = html.unescape(suburb)
                    cities.add(suburb)

    with open(streets_out, "w") as fh:
        for street in sorted(streets):
            fh.write(street + "\n")
    with open(cities_out, "w") as fh:
        for city in sorted(cities):
            fh.write(city + "\n")


def parse_args():
    parser = argparse.ArgumentParser(description='OpenStreetMap City- and Street Name Parser')
    parser.add_argument('-i', '--input',
                        type=str,
                        required=True,
                        help='The directory where the osm files reside.',
                        )
    parser.add_argument('-c', '--cities',
                        type=str,
                        required=True,
                        help='Path to the cities output file',
                        )
    parser.add_argument('-s', '--streets',
                        type=str,
                        required=True,
                        help='Path to the streets output file',
                        )
    arguments = parser.parse_args()

    return arguments


if __name__ == '__main__':
    args = parse_args()
    main(osm_file_root=args.input, cities_out=args.cities, streets_out=args.streets)
