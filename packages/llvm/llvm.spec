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

%global _debug_package 0
%undefine _debugsource_packages
%global _build_id_links none
%global __debug_install_post %{nil}
%global __os_install_post %{nil}
%global _debugsource 0
%global _find_debuginfo 0

%global cross /home/ivan/irix-cross/bin/mips-sgi-irix6.5-
%global host_tablegen /home/ivan/development/openjdk-ports/llvm-5.0.2-build-host/bin/llvm-tblgen

Name:           llvm
Version:        5.0.2
Release:        1.sgug
Summary:        LLVM 5.0.2 library and headers for IRIX 6.5
License:        University of Illinois/NCSA
URL:            https://llvm.org/
Source0:        llvm-5.0.2.src.tar.xz
Source1:        llvm-irix-compat.h
Source2:        llvm-irix-toolchain.cmake
Source3:        llvm-config
# LLVM 5.0.2: IRIX n32 portability (endian macros, /dev/zero mmap,
# getprogpath, statvfs flags, and cross-only libFuzzer).
Patch100:       llvm-5.0.2-irix.patch

%description
LLVM 5.0.2 static libraries, headers, and llvm-config for IRIX 6.5 n32.
Built as a cross-compiled Mips backend for the OpenJDK Shark JIT.

%prep
%setup -q -n llvm-5.0.2.src
%patch100 -p1

%build
mkdir -p build
cd build
cmake .. \
  -DCMAKE_TOOLCHAIN_FILE=%{_sourcedir}/llvm-irix-toolchain.cmake \
  -DCMAKE_BUILD_TYPE=Release \
  -DCMAKE_INSTALL_PREFIX=/usr/sgug \
  -DCMAKE_INSTALL_LIBDIR=lib32 \
  -DCMAKE_INSTALL_BINDIR=bin \
  -DCMAKE_INSTALL_INCLUDEDIR=include \
  -DLLVM_LIBDIR_SUFFIX=32 \
  -DLLVM_TABLEGEN=%{host_tablegen} \
  -DLLVM_NATIVE_BUILD=/home/ivan/development/openjdk-ports/llvm-5.0.2-build-host \
  -DLLVM_HOST_TRIPLE=mips-sgi-irix6.5 \
  -DLLVM_DEFAULT_TARGET_TRIPLE=mips-sgi-irix6.5 \
  -DLLVM_TARGETS_TO_BUILD=Mips \
  -DBUILD_SHARED_LIBS=OFF \
  -DLLVM_ENABLE_ASSERTIONS=OFF \
  -DLLVM_ENABLE_PIC=ON \
  -DLLVM_ENABLE_FFI=OFF \
  -DLLVM_ENABLE_TERMINFO=OFF \
  -DLLVM_ENABLE_ZLIB=OFF \
  -DLLVM_ENABLE_LIBEDIT=ON \
  -DLLVM_INCLUDE_TOOLS=OFF \
  -DLLVM_INCLUDE_UTILS=OFF \
  -DLLVM_INCLUDE_RUNTIMES=OFF \
  -DLLVM_INCLUDE_EXAMPLES=OFF \
  -DLLVM_INCLUDE_TESTS=OFF \
  -DLLVM_INCLUDE_DOCS=OFF \
  -DLLVM_BUILD_TOOLS=OFF \
  -DLLVM_BUILD_UTILS=OFF \
  -DLLVM_BUILD_RUNTIMES=OFF \
  -DLLVM_BUILD_EXAMPLES=OFF \
  -DLLVM_BUILD_TESTS=OFF \
  -DLLVM_BUILD_DOCS=OFF
cmake --build . -- -j16

%install
cd %{_builddir}/llvm-5.0.2.src/build
DESTDIR=%{buildroot} cmake --install . --prefix /usr/sgug --strip
rm -rf %{buildroot}%{_libdir}/cmake
install -d %{buildroot}%{_bindir}
install -m0755 %{SOURCE3} %{buildroot}%{_bindir}/llvm-config

%files
%{_libdir}/libLLVM*.a
%{_libdir}/LLVMHello.so
%{_includedir}/llvm
%{_includedir}/llvm-c
%{_bindir}/llvm-config
%{_bindir}/llvm-tblgen

%changelog
* Wed Dec 23 2026 Ivan <ivan@example.com> - 5.0.2-1.sgug
- Initial IRIX 6.5 n32 cross-build (Mips backend, static libraries)
