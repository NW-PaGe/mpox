"""Add a `state` column to a TSV metadata file.

If the country is the USA, assign the division value to the state.
A dictionary is also provided to match US cities (which are sometimes used as the division) to states
Otherwise `state` is left empty.
"""

import argparse
import pandas as pd
import sys



def add_state_column(metadata, output_path):

    DIVISION_DICT = {
        "Chicago, Ill": "Illinois",
        "Ill, Chicago": "Illinois",
        "Ny, New York City": "New York",
    }

    if "division" not in metadata.columns:
        sys.exit("Error: input file has no 'division' column.")

    division = metadata["division"].map(DIVISION_DICT).fillna(metadata["division"]) # If division matches one of the keys, replace it, otherwise use the existing value
    metadata["state"] = division.where(metadata["country"].str.strip().str.lower().isin(["usa", "united states"]), "") # If country is USA, the division is the state value, otherwise state is empty

    metadata.to_csv(output_path, sep="\t", index=False)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(
        description="Add a 'state' column based on the 'division' column",
        formatter_class=argparse.ArgumentDefaultsHelpFormatter
    )

    parser.add_argument('--metadata', type=str, required=True, help="input metadata tsv file")
    parser.add_argument('--output', type=str, required=True, help="output tsv file")
    args = parser.parse_args()

    metadata = pd.read_csv(args.metadata, delimiter='\t')

    add_state_column(metadata, args.output)