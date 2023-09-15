import sys
from argparse import ArgumentParser
from importlib.metadata import version


import utils.transport
import utils.session
def entry_point():
    parser = ArgumentParser()
    parser.add_argument("-v", "--version", action="store_true")

    args = parser.parse_args()

    if args.version:
        print(version("booost_proto"))
        sys.exit()