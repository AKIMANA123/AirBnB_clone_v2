#!/usr/bin/python3
"""Fabric script that creates and distributes an archive to web servers."""
import os
from datetime import datetime
from fabric.api import env, local, put, run

env.hosts = ["127.0.0.1"]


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


def do_deploy(archive_path):
    """Distribute archive_path to web servers and update current symlink."""
    if not archive_path or not os.path.exists(archive_path):
        return False

    try:
        filename = os.path.basename(archive_path)
        name_no_ext = os.path.splitext(filename)[0]
        release_dir = "/data/web_static/releases/{}".format(name_no_ext)
        tmp_archive = "/tmp/{}".format(filename)
        nested_dir = "{}/web_static".format(release_dir)

        put(archive_path, tmp_archive)
        run("rm -rf {}".format(release_dir))
        run("mkdir -p {}".format(release_dir))
        run("tar -xzf {} -C {}".format(tmp_archive, release_dir))
        run("rm -f {}".format(tmp_archive))

        run(
            "if [ -d '{0}' ]; then "
            "find '{0}' -mindepth 1 -maxdepth 1 -exec mv -t '{1}/' {{}} + && "
            "rmdir '{0}'; "
            "fi".format(nested_dir, release_dir)
        )

        run("chmod -R a+rX /data/web_static")
        run("rm -rf /data/web_static/current")
        run("ln -s {} /data/web_static/current".format(release_dir))
        print("New version deployed!")
        return True
    except Exception:
        return False


def deploy():
    """Pack web_static and deploy the resulting archive to env.hosts."""
    archive_path = do_pack()
    if not archive_path:
        return False
    return do_deploy(archive_path)
