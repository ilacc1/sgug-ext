# IRIX 6.5 N32 cross-build target definitions.
%global _target_os irix
%global _os irix
%global _host_os irix
%global _vendor sgug
%global _gnu %{nil}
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
%global _build_id_links none

Name: irix-stdint
Version: 1.0
Release: 1.sgug
Summary: C99 stdint header for IRIX 6.5
License: Public Domain
BuildArch: noarch
Prefix: /usr/sgug
Source0: stdint.h

%description
Central C99 stdint header for IRIX 6.5 for use under /usr/sgug.
No system stdint ships here, this header unblocks C99 builds.

%install
mkdir -p %{buildroot}%{_prefix}/include
cp %{_sourcedir}/stdint.h %{buildroot}%{_prefix}/include/

%files
%{_prefix}/include/stdint.h
