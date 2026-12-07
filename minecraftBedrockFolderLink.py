import os
import winsound

def MinecraftResourcePacksFolder():
    ResourcePacks = "C:\\Users\\peydo\\AppData\\Roaming\\Minecraft Bedrock\\Users\\Shared\\games\\com.mojang\\resource_packs"
    SyncResourcePacksBedrock = "C:\\Users\\peydo\\NetworkServer\\Network Shortcuts\\Desktop\\SyncFolder\\Resource Packs Bedrock Version"
    os.symlink(ResourcePacks, SyncResourcePacksBedrock)
    winsound.MessageBeep(1)
    print("Link created")