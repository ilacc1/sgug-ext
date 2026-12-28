# IRIX 6.5 N32 cross-build target definitions.
%global _target mips-sgug-irix
%global _target_platform mips-sgug-irix
%global _target_cpu mips
%global _target_os irix
%global _arch mips
%global _os irix
%global _host_os irix
%global _vendor sgug
%global _prefix /usr/sgug
%global _exec_prefix /usr/sgug
%global _bindir /usr/sgug/bin
%global _sbindir /usr/sgug/sbin
%global _sysconfdir /usr/sgug/etc
%global _datadir /usr/sgug/share
%global _includedir /usr/sgug/include
%global _lib /lib32
%global _libdir /usr/sgug/lib32
%global _libexecdir /usr/sgug/libexec
%global _localstatedir /usr/sgug/var
%global _sharedstatedir /usr/sgug/var/lib
%global _mandir /usr/sgug/share/man
%global _infodir /usr/sgug/share/info
%global _docdir /usr/sgug/share/doc
%global _defaultdocdir /usr/sgug/share/doc
%global _buildshell /bin/bash
%global dist .sgug
%global __cc /home/ivan/irix-cross/bin/mips-sgi-irix6.5-gcc
%global __cxx /home/ivan/irix-cross/bin/mips-sgi-irix6.5-g++
%global __ar /home/ivan/irix-cross/bin/mips-sgi-irix6.5-ar
%global __ranlib /home/ivan/irix-cross/bin/mips-sgi-irix6.5-ranlib
%global __ld /home/ivan/irix-cross/bin/mips-sgi-irix6.5-ld
%global __strip /home/ivan/irix-cross/bin/mips-sgi-irix6.5-strip
%global __nm /home/ivan/irix-cross/bin/mips-sgi-irix6.5-nm
%global __objdump /home/ivan/irix-cross/bin/mips-sgi-irix6.5-objdump
%global debug_package %{nil}
%global _isa (mips-32)
%global _build_id_links none

Name:           cups
Version:        2.4.8
Release:        1.sgug
Summary:        Common UNIX Printing System
License:        Apache-2.0 WITH LLVM-exception
URL:            https://openprinting.github.io/cups/
Source0:        cups-%{version}.tar.gz

%global _debug_package 0
%global _debugsource 0
%global _find_debuginfo 0

%description
CUPS printing system (IRIX cross-build).

%prep
%setup -q

%build
export PATH="/home/ivan/irix-cross/bin:$PATH"
export CC=mips-sgi-irix6.5-gcc
export CXX=mips-sgi-irix6.5-g++
export AR=mips-sgi-irix6.5-ar
export RANLIB=mips-sgi-irix6.5-ranlib
sed -i '/#  include <spawn.h>/d' tools/ippeveprinter.c
sed -i '/setenv("TMPDIR"/d' scheduler/conf.c
./configure --host=mips-sgi-irix6.5 --prefix=/usr/sgug --libdir=/usr/sgug/lib32 --with-tls=no --disable-gssapi --disable-dbus --disable-avahi --without-systemd --cache-file=/home/ivan/development/openjdk-ports/cups/config.cache
make -j4

%install
make install DSTROOT=%{buildroot}

%files
/usr/sgug/bin
/usr/sgug/sbin
/usr/sgug/lib32
/usr/sgug/lib
/usr/sgug/include
/usr/sgug/share
/usr/sgug/etc
/usr/sgug/var
/etc
/usr/share/applications
/usr/share/icons

%changelog
* Sat Dec 19 2026 Ivan <ivan@example.com> - 2.4.8-1.sgug
- Initial IRIX cross-build
