from pathlib import Path
from ament_index_python.packages import PackageNotFoundError, get_package_share_directory

PACKAGE_NAME = 'gazebo_sim'
try:
    PACKAGE_PATH = get_package_share_directory(PACKAGE_NAME)
except PackageNotFoundError:
    raise RuntimeError(f"Package '{PACKAGE_NAME}' not found. Ensure it is built and sourced correctly.")

DEFAULT_BRIDGE_CONFIG = str(Path(PACKAGE_PATH) / 'config' / 'bridge.yaml')
