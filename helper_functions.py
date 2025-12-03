import uuid
import os


def generate_unique_id(*, prefix):
    """ use uuid to generate unique ids """
    unique_id = uuid.uuid4()
    return f"{prefix}_{unique_id}"


def write_to_csv(df, filename):
    """ Write dataframe to csv file """
    #write data to a csv file inside a data_gen folder
    try:
        os.makedirs("data_gen", exist_ok=True)
        df.to_csv(f"data_gen/{filename}", index=False)
        print(f"Data written to data_gen/{filename}")
        return True
    except Exception as e:
        print(f"Error writing to csv: {e}")
        return False