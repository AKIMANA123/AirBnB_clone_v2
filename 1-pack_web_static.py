#!/usr/bin/python3
"""Fabric script that generates a .tgz archive from web_static folder."""
import os
from datetime import datetime
from fabric.api import local


def do_pack():
    """Create a compressed archive of web_static in versions/."""
    try:
        if not os.path.isdir("web_static"):
            return None
        os.makedirs("versions", exist_ok=True)
        now = datetime.now()
        timestamp = now.strftime("%Y%m%d%H%M%S")
        archive_path = "versions/web_static_{}.tgz".format(timestamp)
        res = local("tar -cvzf {} web_static".format(archive_path))
        if res.failed or not os.path.exists(archive_path):
            return None
        return archive_path
    except Exception:
        return None
