import os
import toml
from ringkaz.constants import RINGKAZ_BASE_DIR_NAME

def get_config_dir():
    """Returns the path to the ringkaz config directory."""
    # Expand user home directory using the constant
    return os.path.expanduser(f"~/{RINGKAZ_BASE_DIR_NAME}/config")

def get_base_dir():
    """Returns the path to the ringkaz base directory."""
    return os.path.expanduser(f"~/{RINGKAZ_BASE_DIR_NAME}")

def create_config_dir():
    """Creates the ringkaz config directory if it doesn't exist."""
    config_dir = get_config_dir()
    os.makedirs(config_dir, exist_ok=True)
    print(f"Config directory ensured at: {config_dir}")

def save_config(data, filename="settings.toml", directory=None):
    """Saves configuration data to a TOML file."""
    if directory is None:
        target_dir = get_config_dir()
    else:
        target_dir = directory
        
    os.makedirs(target_dir, exist_ok=True) # Ensure the target directory exists
    filepath = os.path.join(target_dir, filename)
    try:
        with open(filepath, 'w') as f:
            toml.dump(data, f)
        print(f"Config saved to: {filepath}")
    except Exception as e:
        print(f"Error saving config to {filepath}: {e}")

def load_config(filename="settings.toml"):
    """Loads configuration data from a TOML file."""
    config_dir = get_config_dir()
    filepath = os.path.join(config_dir, filename)
    if os.path.exists(filepath):
        try:
            with open(filepath, 'r') as f:
                return toml.load(f)
        except Exception as e:
            print(f"Error loading config from {filepath}: {e}")
            return {}
    return {}