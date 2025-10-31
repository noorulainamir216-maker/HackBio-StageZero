# -*- coding: utf-8 -*-
"""
team_asparagine_script.py

"""

import pandas as pd


#  DATA SECTION 
# Define team data as a dictionary
data = {
    "name": [
        "Ayşenur Akcan",
        "Oni David Sunday",
        "Noor Ul Ain Amir",
        "Özlem Kalkan",
        "Daria Kriuchkova",
        "Minenhle Mayisela"
    ],
    "slack_username": [
        "@Ayşenur Akcan",
        "@Sunday",
        "@Noor Ul Ain Amir",
        "@anyavala",
        "@Daria",
        "@Minenhle Mayisela"
    ],
    "country": [
        "Türkiye",
        "Nigeria",
        "Pakistan",
        "Türkiye / Ukraine",
        "Ukraine",
        "Eswatini / South Africa"
    ],
    "hobby": [
        "Mending something",
        "Reading",
        "Baking",
        "Doing sport",
        "Knitting",
        "Reading"
    ],
    "affiliation": [
        "Istanbul Technical University",
        "Wageningen University and Research",
        "Forman Christian College, University",
        "Bonn University",
        "Kharkiv Polytechnic Institute",
        "University of the Witwatersrand"
    ],
    "fav_gene_seq": [
        "TP53 - ATGGAGGAGCCGCAGTCAGATCCTAGCGTCGAGCCCCCTC",
        "AKT1 - TCTTCTCCCACTCCCCAGCAAAGTCCCCCTTTTGTGAGTG",
        "SHH - ACAAGCTCTCCAGGCTTGCTACCATTTAAAATCAGACTCT",
        "8OHY - ATGGCTCAAAGCACTGTTTTGCCTATGCACTGTTTATACG",
        "BRCA1 - ATGGAAGTTGTCATTTTGTGTTTCCAGGATTTATTTGCTC",
        "LMNA - GACAAATTCCTTGACCCGAGGAGGATAGGGATGTGGCCTT"
    ]
}

# Convert the dictionary to a pandas DataFrame
try:
    df = pd.DataFrame(data)
except Exception as e:
    print(f"Error creating DataFrame: {e}")
    df = pd.DataFrame()  # Empty fallback


# ---------------------- CLASS SECTION ----------------------
class TeamAsparagine:
    """
    A class to represent Team Asparagine and display information about its members.
    """

    def __init__(self, dataframe):
        """
        Initializes the TeamAsparagine instance with a pandas DataFrame.

        Args:
            dataframe (pd.DataFrame): DataFrame containing team member data
        """
        if not isinstance(dataframe, pd.DataFrame):
            raise TypeError("Input must be a pandas DataFrame.")
        self.df = dataframe

    def safe_column_access(self, column):
        """
        Safely accesses a column from the DataFrame with error handling.

        Args:
            column (str): The column name to access

        Returns:
            pd.Series or None: The requested column data, or None if column missing
        """
        try:
            return self.df[column]
        except KeyError:
            print(f"Error: Column '{column}' not found in DataFrame.")
            return None

    def show_members(self):
        """Prints the names of all team members."""
        try:
            print("Team Members:")
            for name in self.safe_column_access("name") or []:
                print(f"- {name}")
            print()
        except Exception as e:
            print(f"Error displaying members: {e}")

    def show_usernames(self):
        """Prints each member's name and Slack username."""
        try:
            print("Slack Usernames:")
            for _, row in self.df.iterrows():
                print(f"{row['name']}: {row['slack_username']}")
            print()
        except KeyError as e:
            print(f"Missing column: {e}")

    def show_countries(self):
        """Prints each member's name and country."""
        try:
            print("Countries:")
            for _, row in self.df.iterrows():
                print(f"{row['name']}: {row['country']}")
            print()
        except KeyError as e:
            print(f"Missing column: {e}")

    def show_hobbies(self):
        """Prints each member's name and hobby."""
        try:
            print("Hobbies:")
            for _, row in self.df.iterrows():
                print(f"{row['name']}: {row['hobby']}")
            print()
        except KeyError as e:
            print(f"Missing column: {e}")

    def show_affiliations(self):
        """Prints each member's name and institutional affiliation."""
        try:
            print("Affiliations:")
            for _, row in self.df.iterrows():
                print(f"{row['name']}: {row['affiliation']}")
            print()
        except KeyError as e:
            print(f"Missing column: {e}")

    def show_fav_sequences(self):
        """Prints each member's favorite gene and DNA sequence."""
        try:
            print("Favourite DNA Sequences:")
            for _, row in self.df.iterrows():
                print(f"{row['name']}: {row['fav_gene_seq']}")
            print()
        except KeyError as e:
            print(f"Missing column: {e}")


# ---------------------- TEST FUNCTION ----------------------
def run_tests(team_df):
    """
    Runs basic validation tests to ensure data integrity.

    Args:
        team_df (pd.DataFrame): The team data to test
    """
    print("Running basic data validation tests...\n")

    required_columns = [
        "name",
        "slack_username",
        "country",
        "hobby",
        "affiliation",
        "fav_gene_seq"
    ]

    # Test 1: All required columns exist
    missing_cols = [col for col in required_columns if col not in team_df.columns]
    if missing_cols:
        print(f"❌ Missing columns: {missing_cols}")
    else:
        print("✅ All required columns are present.")

    # Test 2: No empty rows
    if team_df.isnull().values.any():
        print("⚠️ Some fields contain missing values.")
    else:
        print("✅ No missing values in data.")

    # Test 3: At least one record exists
    if len(team_df) > 0:
        print(f"✅ DataFrame contains {len(team_df)} records.\n")
    else:
        print("❌ DataFrame is empty.\n")


# ---------------------- MAIN EXECUTION SECTION ----------------------
if __name__ == "__main__":
    try:
        # Run validation tests first
        run_tests(df)

        # Display team info
        team = TeamAsparagine(df)
        team.show_members()
        team.show_usernames()
        team.show_countries()
        team.show_hobbies()
        team.show_affiliations()
        team.show_fav_sequences()

    except Exception as e:
        print(f"Unexpected error during execution: {e}")
