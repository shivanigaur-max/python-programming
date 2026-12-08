"""Entry point of the data processing project.

This file only coordinates the work. It calls the functions from
data_transformations.py in order: fetch, clean, save.

Run it from the project folder with:  python src/main.py

Note the `if __name__ == "__main__":` block at the bottom of the file.
It makes sure main() only runs when we run this file directly, and not
when another file imports it. See the explanation above that block.
"""

from data_transformations import fetch_data, clean_data, save_data


def main():
    """Run the whole data processing pipeline from start to finish.

    Steps:
        1. fetch_data()  - get the raw data
        2. clean_data()  - fix or remove bad values
        3. save_data()   - store the cleaned result
    """
    data = fetch_data()
    cleaned_data = clean_data()
    save_data()
    print("Data processing complete.")


# Why do we use `if __name__ == "__main__":`?
#
# Every Python file has a built-in variable called __name__.
#   - When we run the file directly (python main.py), Python sets
#     __name__ to "__main__", so the code below runs.
#   - When another file imports this one (import main), __name__ is
#     set to "main" (the module name), so the code below does NOT run.
#
# Without the check, simply importing main.py would start the whole
# pipeline as a side effect. With it, the file can be both a script
# we run and a module we import (for example in tests).
if __name__ == "__main__":
    main()