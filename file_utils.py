import os
import json

def read_json(file_path):
  """Read and return data from a JSON file."""
  try:
    with open(file_path, "r", encoding="utf-8") as f:
      return json.load(f)
  except FileNotFoundError:
    print(f"Error: File '{file_path}' not found.")
    return None
  except json.JSONDecodeError:
    print(f"Error: File '{file_path}' contains invalid JSON.")
    return None


def write_json(file_path, data):
  """Write data to a JSON file with pretty formatting."""
  try:
    with open(file_path, "w", encoding="utf-8") as f:
      json.dump(data, f, indent=2, ensure_ascii=False)
  except TypeError:
    raise Exception("Unable to write to file.")
  