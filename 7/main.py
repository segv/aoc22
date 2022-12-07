#!/usr/bin/env python3
from pprint import pformat
import re
import logging

logging.basicConfig(level=logging.INFO, format="%(message)s")
log = logging.getLogger(__name__)


class Dir:
    def __init__(self, name, parent):
        self.parent = parent
        self.name = name
        self.dirs = {}
        self.size = 0

    def cd(self, dir):
        if dir not in self.dirs:
            self.dirs[dir] = Dir(name=dir, parent=self)
        return self.dirs[dir]

    def path(self):
        here = self
        path = []
        while here:
            path.append(here.name)
            here = here.parent
        path.reverse()
        return path

    @property
    def total_size(self):
        return self.size + sum(d.total_size for d in self.dirs.values())


pwd = ROOT = Dir(name="", parent=None)


for line in (line.strip() for line in open("./input").readlines()):
    if line == "$ cd /":
        pwd = ROOT
    elif line == "$ cd ..":
        pwd = pwd.parent
    elif m := re.match(r"[$] cd (.*)", line):
        pwd = pwd.cd(m[1])
    elif m := re.match(r"(\d+) (.*)", line):
        pwd.size += int(m[1])
    log.debug(line + " => " + pformat(pwd.path()))


log.debug("--------------------------------")


class SmallDirTotal:
    def __init__(self):
        self.total = 0

    def find(self, dir):
        log.debug(pformat(dir.path()) + ": " + str(dir.total_size))
        if dir.total_size <= 100000:
            self.total += dir.total_size
        for nested in dir.dirs.values():
            self.find(nested)
        return self


log.info(SmallDirTotal().find(ROOT).total)


log.debug("--------------------------------")


# The total disk space available to the filesystem is 70000000.  To
# run the update, you need unused space of at least 30000000.  You
# need to find a directory you can delete that will free up enough
# space to run the update.


class DeletionTarget:
    def __init__(self):
        self.target = None

        DISK_TOTAL = 70000000
        USED = ROOT.total_size
        log.debug(f"Used: {USED} ")
        FREE = DISK_TOTAL - USED
        log.debug(f"Free: {FREE} ")
        NEEDED = 30000000
        self.MISSING = NEEDED - FREE
        log.debug(f"Missing: {self.MISSING} ")

    def find(self, dir):
        log.debug(pformat(dir.path()) + ": " + str(dir.total_size))
        if dir.total_size > self.MISSING:
            if self.target is None or self.target.total_size > dir.total_size:
                self.target = dir
        for nested in dir.dirs.values():
            self.find(nested)
        return self


log.info(DeletionTarget().find(ROOT).target.total_size)
