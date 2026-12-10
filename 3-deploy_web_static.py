#!/usr/bin/python3
"""Fabric script that creates and distributes an archive to web servers."""
from fabric.api import env
from importlib import import_module

pack_mod = import_module("1-pack_web_static")
deploy_mod = import_module("2-do_deploy_web_static")

do_pack = pack_mod.do_pack
do_deploy = deploy_mod.do_deploy

env.hosts = ["<IP_WEB_01>", "<IP_WEB_02>"]
env.user = "ubuntu"


def deploy():
    """Pack web_static and deploy the resulting archive to env.hosts."""
    archive_path = do_pack()
    if not archive_path:
        return False
    return do_deploy(archive_path)
