import pandas as pd
import argparse
import logging

logging.basicConfig(
    filename="converter.log",
    level=logging.INFO,
    format="%(asctime)s - %(message)s"
)

def convert_csv(input_file, output_file):
    try:
        df = pd.read_csv(input_file)

        df.columns = [col.strip().lower().replace(" ", "_") for col in df.columns]

        df.fillna("N/A", inplace=True)

        for col in df.columns:
            try:
                df[col] = pd.to_datetime(df[col])
            except:
                pass

        rename_cols = {
            "fname": "first_name",
            "lname": "last_name"
        }

        df.rename(columns=rename_cols, inplace=True)

        df.to_excel(output_file, index=False)
        logging.info(f"Converted: {input_file} -> {output_file}")
        print("Conversion completed")

    except FileNotFoundError:
        logging.error("Input file not found")
        print("File not found")

    except pd.errors.EmptyDataError:
        logging.error("CSV file is empty")
        print("CSV file is empty")

    except Exception as e:
        logging.error(f"Error: {e}")
        print("Something went wrong")


parser = argparse.ArgumentParser()

parser.add_argument(
    "--input",
    required=True,
    help="Input CSV file"
)

parser.add_argument(
    "--output",
    required=True,
    help="Output Excel file"
)
args = parser.parse_args()
convert_csv(args.input, args.output)



