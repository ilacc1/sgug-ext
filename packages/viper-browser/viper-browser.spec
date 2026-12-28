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

%define _target_os irix
Name:           viper-browser
Version:        0.5
Release:        3%{?dist}
Summary:        Qt web browser
License:        GPLv3
URL:            https://github.com/LeFroid/Viper-Browser
Source0:        %{name}-%{version}.tar.gz
Source1:        viper-browser.mips.bin
# Viper Browser 0.5 (a2e7fb8): Qt 5.13.2 needs explicit QStyle includes.
# Viper Browser 0.5 (a2e7fb8): IxQuick is discontinued, so use Google defaults.
# Viper Browser 0.5: bounded page-coordinate tile cache in WebView/Settings (viper-browser-tiling.patch).

BuildRequires:  gcc-c++
BuildRequires:  qt5-qtbase-devel
BuildRequires:  qt5-qtwebkit-devel
# Viper Browser 0.5: sgug IRIX provides qmake-qt5 through qt5-qtbase-devel; qt5-rpm-macros is unavailable.
#BuildRequires:  qt5-rpm-macros

%description
Viper is a web browser built with Qt.

%prep
%setup -q

%build
true

%install
%{__install} -D -m0755 %{SOURCE1} %{buildroot}%{_bindir}/viper-browser

%files
%{_bindir}/viper-browser
