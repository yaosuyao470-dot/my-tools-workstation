import os

def OneDriveCloudMainFolder(path, symlink):
    os.symlink(path, symlink, target_is_directory=True)
    print("Link Created")