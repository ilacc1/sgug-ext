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

%global cross mips-sgi-irix6.5
%global sysroot /home/ivan/irix-sysroot
%global sgugroot %{sysroot}/usr/sgug
%global debug_package %{nil}

Name:           nspr
Version:        4.21.1
Release:        1%{?dist}
Summary:        Netscape Portable Runtime
License:        MPLv2.0
URL:            https://www.mozilla.org/projects/nspr/
Source0:        %{name}-%{version}.tar.gz

Patch100:       nspr-100-irix-drop-immu.patch
Patch101:       nspr-101-irix-n32-asm.patch
Patch102:       nspr-102-irix-no-setname.patch
Patch103:       nspr-103-irix-gnu-ld-shared.patch
Patch104:       nspr-104-irix-asm-abicalls.patch
Patch105:       nspr-105-irix-interval-init.patch

BuildRequires:  gcc
BuildRequires:  make

%description
NSPR provides platform independence for non-GUI operating system
facilities. These facilities include threads, thread synchronization,
normal file and network I/O, interval timing and calendar time, basic
memory management and shared library linking.

%package devel
Summary:        Development libraries for the Netscape Portable Runtime
Requires:       %{name}%{?_isa} = %{version}-%{release}
Requires:       /usr/sgug/bin/pkg-config

%description devel
Header files and development tools for the Netscape Portable Runtime.

%prep
%autosetup -n %{name}-%{version} -p1

%build
export CC=%{cross}-gcc
export CXX=%{cross}-g++
export AR=%{cross}-ar
export RANLIB=%{cross}-ranlib
export LD=%{cross}-ld
export STRIP='%{cross}-strip -f'
./nspr/configure \
  --host=%{cross} \
  --target=%{cross} \
  --build=x86_64-pc-linux-gnu \
  --prefix=/usr/sgug \
  --exec-prefix=/usr/sgug \
  --libdir=/usr/sgug/lib32 \
  --enable-n32 \
  --with-pthreads \
  --enable-ipv6 \
  --disable-debug \
  --enable-optimize
%{__make} -C config -B HOST_CC=gcc HOST_CXX=g++ HOST_CFLAGS= HOST_CXXFLAGS= HOST_LDFLAGS=
%{__make} %{?_smp_mflags} \
  HOST_CC=gcc HOST_CXX=g++ \
  AR=%{cross}-ar \
  LD=%{cross}-ld \
  STRIP='%{cross}-strip -f' \
  AS='%{cross}-gcc -Wp,-P -x assembler-with-cpp -D_ASM -mips3 -mabi=n32 $(INCLUDES)' \
  DSO_LDOPTS='-L%{sysroot}/usr/lib32 -L%{sgugroot}/lib32'

%install
%{__make} install DESTDIR=%{buildroot} \
  HOST_CC=gcc HOST_CXX=g++ \
  AR=%{cross}-ar \
  LD=%{cross}-ld \
  STRIP='%{cross}-strip -f' \
  AS='%{cross}-gcc -Wp,-P -x assembler-with-cpp -D_ASM -mips3 -mabi=n32 $(INCLUDES)' \
  DSO_LDOPTS='-L%{sysroot}/usr/lib32 -L%{sgugroot}/lib32'
rm -f %{buildroot}%{_libdir}/*.a
rm -f %{buildroot}%{_bindir}/compile-et.pl %{buildroot}%{_bindir}/prerr.properties
rm -f %{buildroot}%{_datadir}/aclocal/nspr.m4
rm -rf %{buildroot}%{_includedir}/nspr/md

%files
%license nspr/LICENSE
%{_libdir}/libnspr4.so
%{_libdir}/libplc4.so
%{_libdir}/libplds4.so

%files devel
%{_includedir}/nspr
%{_libdir}/pkgconfig/nspr.pc
%{_bindir}/nspr-config

%changelog
* Sun Dec 13 2026 SGUG RSE <sgug-rse@localhost> - 4.21.1-1
- Initial IRIX cross-build.
