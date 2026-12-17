# Supported targets: el9, el10

%global source_date_epoch_from_changelog 0

%{!?lua_version:%global lua_version %(lua -e 'print(string.sub(_VERSION, 5))' || echo 0)}
%global luazver %(x=%{lua_version}; echo ${x/.})

%define lua_zlib_version 1.4
%define lua_zlib_xprefix lua-zlib-%{lua_zlib_version}

Name: lua%{luazver}z-zlib
Version: %{lua_zlib_version}
Release: 1%{?dist}.zenetys
Summary: Simple streaming interface to zlib for Lua
License: MIT
URL: https://github.com/brimworks/lua-zlib

Source0: https://github.com/brimworks/lua-zlib/archive/refs/tags/v%{lua_zlib_version}.tar.gz#/%{lua_zlib_xprefix}.tar.gz

BuildRequires: gcc
BuildRequires: lua
BuildRequires: lua-devel
BuildRequires: lua-rpm-macros
BuildRequires: make
BuildRequires: zlib-devel

%description
Simple streaming interface to zlib for Lua: deflate, inflate, gzip and
zlib streams, crc32 and adler32.

%prep
%setup -n %{lua_zlib_xprefix}

%build
# A Lua module does not link against liblua: the interpreter provides
# the symbols.
%make_build linux \
    INCDIR='-I%{_includedir}' \
    CFLAGS='%{build_cflags} -fPIC' \
    LDFLAGS='%{build_ldflags} -shared -fPIC' \
    LIBS='-lz -lm'

%install
install -d %{buildroot}%{lua_libdir}
%make_install LUACPATH='%{buildroot}%{lua_libdir}'

%check
lua test.lua

%files
%defattr(-,root,root,-)
%license LICENCE
%doc README.md

%{lua_libdir}/zlib.so
