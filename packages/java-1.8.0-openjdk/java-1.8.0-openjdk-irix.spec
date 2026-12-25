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
Release:        4.sgug
Summary:        OpenJDK 8 SDK for IRIX
License:        GPLv2 with exceptions
URL:            https://openjdk.java.net/
Source0:        jdk8u272-b10.tar.gz
# IRIX 6.5 n32 port: Zero interpreter, Shark JIT LLVM 5.0.2 MCJIT backend,
# IRIX runtime fixes, native SGI Audio backend, and X11/MIT-SHM Java2D
# graphics with fontconfig/Type1 font support.
Patch100:       openjdk8-irix.patch

%description
OpenJDK 8 SDK with the Shark JIT compiled via LLVM MCJIT, cross-built
for IRIX 6.5 n32.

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
  --with-jvm-variants=zeroshark \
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
cp -a build/irix-mips-normal-zeroshark-release/images/j2sdk-image/. %{buildroot}%{jvmhome}/
install -d %{buildroot}/usr/sgug/bin
for f in %{buildroot}%{jvmhome}/bin/*; do
  ln -sf ../lib/jvm/java-1.8.0-openjdk/bin/$(basename "$f") %{buildroot}/usr/sgug/bin/$(basename "$f")
done

%files
%{jvmhome}
/usr/sgug/bin/*

%changelog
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
