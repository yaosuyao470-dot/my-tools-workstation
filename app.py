import os as os

def documentsLink():
    documentsPath = r'C:\\Users\\peydo\\Documents'
    documentsSymLink = r'C:\\Users\\peydo\\NetworkServer\\Network Shortcuts\\Desktop\\Sub Folder\\Documents'
    os.symlink(documentsPath, documentsSymLink, target_is_directory=True)
    print("Link created")

def onedriveDownloadFolder():
    SavedFromChrome = r'C:\\Users\\peydo\\NetworkServer\\Network Shortcuts\\OneDrive\\Downloads'
    DesktopWorkstationFolder = r'C:\\Users\\peydo\\NetworkServer\\Network Shortcuts\\Desktop\\Sub Folder\\MyDownloadFolder'
    os.symlink(SavedFromChrome,  DesktopWorkstationFolder, target_is_directory=True)
    print("Link created")

def networkserverFolder():
    NetWorkServerLocation = r'C:\\Users\\peydo\\NetworkServer'
    SubLink = r'C:\\Users\\peydo\\NetworkServer\\Network Shortcuts\\Desktop\\Sub Folder\\NetworkServer'
    os.symlink(NetWorkServerLocation, SubLink, target_is_directory=True)
    print("Link created")

def MinecraftWorldSymlink():
    minecraftBedrockWorld = r'C:\\Users\\peydo\\AppData\\Roaming\\Minecraft Bedrock\\Users\\13451980103026866941\\games\\com.mojang\\minecraftWorlds'
    minecraftBedrockSyncWorld = r'C:\\Users\\peydo\\NetworkServer\\Network Shortcuts\\Desktop\\Sub Folder\\Folder Shortcuts\\MinecraftBedrockWorlds'
    os.symlink(minecraftBedrockWorld,minecraftBedrockSyncWorld, target_is_directory=True)
    print("Link created")
