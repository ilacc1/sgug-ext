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
%global sysroot /home/ivan/irix-sysroot/usr/sgug
%global bootjdk /home/ivan/development/openjdk-ports/openjdk8/bootjdk/usr/lib/jvm/java-1.8.0-openjdk-1.8.0.272.b10-0.fc31.x86_64
%global jvmhome /usr/sgug/lib/jvm/java-1.8.0-openjdk

Name:           java-1.8.0-openjdk
Version:        1.8.0.272.b10
Release:        9.sgug
Summary:        OpenJDK 8 SDK for IRIX
License:        GPLv2 with exceptions
URL:            https://openjdk.java.net/
Source0:        jdk8u272-b10.tar.gz
# IRIX 6.5 n32 port: C2 Server JIT N32 backend, MethodHandles support,
# IRIX runtime fixes, native SGI Audio backend, and X11/MIT-SHM Java2D
# graphics with fontconfig/Type1 font support.
Patch100:       openjdk8-irix.patch

%description
OpenJDK 8 SDK with the C2 Server JIT, cross-built for IRIX 6.5 n32.

%prep
%setup -q -n jdk8u-jdk8u272-b10
%patch100 -p1

%build
cd %{_builddir}/jdk8u-jdk8u272-b10
export PATH="/home/ivan/irix-cross/bin:$PATH:%{sysroot}/bin"
export CC=%{cross}gcc
export CXX=%{cross}g++
export LIBFFI_CFLAGS="-I%{sysroot}/include"
export LIBFFI_LIBS="-L%{sysroot}/lib32 -lffi"
bash ./configure \
  --host=mips-sgi-irix6.5 \
  --build=x86_64-linux-gnu \
  --target=mips-sgi-irix6.5 \
  --prefix=/usr/sgug \
  --libdir=/usr/sgug/lib32 \
  --with-boot-jdk=%{bootjdk} \
  --with-cups=%{sysroot} \
  --with-freetype-include=%{sysroot}/include/freetype2 \
  --with-freetype-lib=%{sysroot}/lib32 \
  --with-jvm-variants=server \
  --disable-debug-symbols \
  --with-debug-level=release \
  --with-extra-cflags="-include %{_builddir}/jdk8u-jdk8u272-b10/jdk/src/solaris/native/common/irix_compat.h" \
  --with-extra-cxxflags="-include %{_builddir}/jdk8u-jdk8u272-b10/jdk/src/solaris/native/common/irix_compat.h" \
  --with-extra-ldflags="-L%{sysroot}/lib32 -L/home/ivan/irix-sysroot/usr/lib32 -Wl,-rpath,/usr/sgug/lib/jvm/java-1.8.0-openjdk/jre/lib/mips/jli -Wl,-rpath,/usr/sgug/lib/jvm/java-1.8.0-openjdk/jre/lib/mips -Wl,-rpath,/usr/sgug/lib/jvm/java-1.8.0-openjdk/jre/lib/mips/server -Wl,-rpath,/usr/sgug/lib32" \
  ac_cv_c_bigendian=yes \
  AR=%{cross}ar NM=%{cross}nm GNM=%{cross}nm STRIP=%{cross}strip \
  READELF=%{cross}readelf OBJCOPY=%{cross}objcopy BUILD_LD=/usr/bin/cc
make JOBS=16 images

%install
cd %{_builddir}/jdk8u-jdk8u272-b10
install -d %{buildroot}%{jvmhome}
cp -a build/irix-mips-normal-server-release/images/j2sdk-image/. %{buildroot}%{jvmhome}/
install -d %{buildroot}/usr/sgug/bin
for f in %{buildroot}%{jvmhome}/bin/*; do
  ln -sf ../lib/jvm/java-1.8.0-openjdk/bin/$(basename "$f") %{buildroot}/usr/sgug/bin/$(basename "$f")
done

%files
%{jvmhome}
/usr/sgug/bin/*

%changelog
* Mon Dec 28 2026 Ivan <ivan@example.com> - 1.8.0.272.b10-9.sgug
- Use a 16 MB default initial heap on IRIX

* Mon Dec 28 2026 Ivan <ivan@example.com> - 1.8.0.272.b10-8.sgug
- Fix IRIX timed-wait clock mismatch causing idle CPU spin and gettimeofday storm

* Mon Dec 28 2026 Ivan <ivan@example.com> - 1.8.0.272.b10-7.sgug
- Fix IRIX libnet NET_* close/I/O backend for web servers and sockets

* Sun Dec 27 2026 Ivan <ivan@example.com> - 1.8.0.272.b10-6.sgug
- Remove spurious /proc/cpuinfo warning on IRIX
- Default IRIX heap to 16 MB initial / 32 MB max so the VM starts without -Xmx
- Add IRIX NIO UnixConstants template so NIO file I/O works

* Sun Dec 27 2026 Ivan <ivan@example.com> - 1.8.0.272.b10-5.sgug
- Add C2 Server JIT N32 backend for IRIX
- Fix N32 native calls, MethodHandles, long/double, monitor, and interpreter paths

* Fri Dec 25 2026 Ivan <ivan@example.com> - 1.8.0.272.b10-4.sgug
- Fix Shark invokeinterface calls to java.lang.Object methods
- Tune Shark defaults on IRIX: disable OSR, raise compile threshold, aggressive codegen

* Wed Dec 23 2026 Ivan <ivan@example.com> - 1.8.0.272.b10-3.sgug
- Add native IRIX SGI Audio JavaSound backend
- Fix AWT library loading, MethodHandle intrinsics, fontconfig, and Java2D
  rendering through X11/MIT-SHM
- Disable incompatible GLX pipeline with graceful X11 fallback

* Wed Dec 23 2026 Ivan <ivan@example.com> - 1.8.0.272.b10-2.sgug
- Build Shark JIT variant with LLVM 5.0.2 MCJIT

* Sun Dec 20 2026 Ivan <ivan@example.com> - 1.8.0.272.b10-1.sgug
- Initial IRIX n32 cross-build (Zero VM)
