#!/usr/bin/python3
"""Fabric script that distributes an archive to web servers."""
import os
from fabric.api import env, put, run

env.hosts = ["127.0.0.1"]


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
            "cp -r {0}/. {1}/ && rm -rf {0}; "
            "fi".format(nested_dir, release_dir)
        )

        run("chmod -R a+rX {}".format(release_dir))
        run("chmod 755 /data /data/web_static /data/web_static/releases")
        run("rm -rf /data/web_static/current")
        run("ln -s {} /data/web_static/current".format(release_dir))
        print("New version deployed!")
        return True
    except Exception:
        return False
