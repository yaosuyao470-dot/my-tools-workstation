import os

class iCloudDriveAppCloudFolder:
    def iCloudDriveSymLink(targetFolder, makedir):
        os.symlink(targetFolder, makedir, target_is_directory=True)