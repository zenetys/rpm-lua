#!/bin/bash -xe

# When the specs are parsed, before their build dependencies are
# installed, %lua_version (package name, module directory) comes from
# running lua if no macro defines it. el8 has no lua-rpm-macros: lua must
# be there first.
if [[ $DIST_VERSION == 8 ]]; then
    dnf -y install lua
fi
