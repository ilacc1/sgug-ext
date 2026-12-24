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
