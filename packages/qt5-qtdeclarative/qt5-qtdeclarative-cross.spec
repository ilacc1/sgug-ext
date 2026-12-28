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

## qt5-qtdeclarative IRIX cross-build spec (Linux host -> IRIX 6.5 N32).
## Built with host qmake 5.13.2, custom linux-irix-g++ mkspec, qt-irix.conf
## (-qtconf) and QMAKEMODULES pointing at the sysroot target Qt. See the
## cross-build notes for the full build environment. Produces the same
## binary layout as the native RSE spec.
%global qt_module qtdeclarative

# IRIX/RSE install layout (self-contained: no RSE rpm macros on the host).
%global _prefix /usr/sgug
%global _libdir %{_prefix}/lib32
%global _bindir %{_prefix}/bin
%global _includedir %{_prefix}/include
%global _datadir %{_prefix}/share
%global _docdir %{_datadir}/doc
%global _mandir %{_datadir}/man
%global _isa .mips
# RSE rpm does not resolve arch-qualified Requires (name.arch matches
# nothing even when installed), so Requires below use bare names.
# Auto-detected /usr/bin/pkg-config (from .pc files) does not exist on
# IRIX (RSE ships /usr/sgug/bin/pkg-config); exclude the wrong path.
%global __requires_exclude ^/usr/bin/pkg-config$
%global _qt5_prefix %{_prefix}
%global _qt5_archdatadir %{_libdir}/qt5
%global _qt5_bindir %{_qt5_archdatadir}/bin
%global _qt5_datadir %{_datadir}/qt5
%global _qt5_docdir %{_docdir}/qt5
%global _qt5_examplesdir %{_qt5_archdatadir}/examples
%global _qt5_headerdir %{_includedir}/qt5
%global _qt5_libdir %{_libdir}
%global _qt5_libexecdir %{_qt5_archdatadir}/libexec
%global _qt5_plugindir %{_qt5_archdatadir}/plugins
%global _qt5_qmldir %{_qt5_archdatadir}/qml
%global _qt5_translationdir %{_datadir}/qt5/translations

# The RPM OS tag must be exactly "irix" (what RSE rpm writes and
# checks); the mips-sgi-irix6.5 triplet would otherwise tag irix6.5.
%define _target_os irix

# RSE ships no debuginfo packages; binaries are stripped at install.
%global debug_package %{nil}
# No brp scripts: the host brp-strip cannot handle N32 binaries, and this
# package ships no man pages needing compression. Stripping is done
# explicitly in %%install with the cross strip.
%global __os_install_post %{nil}

Summary: Qt5 - QtDeclarative component
Name:    qt5-%{qt_module}
Version: 5.13.2
Release: 1%{?dist}
License: LGPLv2 with exceptions or GPLv3 with exceptions
Url:     http://www.qt.io
Source0: https://download.qt.io/official_releases/qt/5.13/%{version}/submodules/%{qt_module}-everywhere-src-%{version}.tar.xz

# Use %%{buildroot} directly: the host rpm leaves %%{_arch} literal in the
# path, but %%install and %%files then agree, as in the qtbase cross spec.
# Install tree lands nested under the sysroot prefix (qt.conf Prefix), so
# every staging path below needs this infix.
%global sysroot /tmp/sgug/qtstage2
%global hostdata /tmp/sgug/qtdecl-hostdata

# header file to workaround multilib issue
# https://bugzilla.redhat.com/show_bug.cgi?id=1441343
Source5: qv4global_p-multilib.h

## upstream patches

## upstreamable patches

# IRIX 6.5 port (Qt 5.13.2): GCC 9 hides std C99 math so builtins fill in
# isnan/isinf etc; WTF has no MAP_ANON so anonymous mappings use /dev/zero;
# qmltestrunner and the qmltest example link QtQuick explicitly.
Patch100: qt5-qtdeclarative.irixfixes.patch

# filter qml provides
%global __provides_exclude_from ^%{_qt5_archdatadir}/qml/.*\\.so$

Obsoletes: qt5-qtjsbackend < 5.2.0
Obsoletes: qt5-qtdeclarative-render2d < 5.7.1-10

# Cross note: the build needs the mips-sgi-irix6.5 cross gcc/binutils and
# the sysroot target Qt staged beforehand (see the cross-build notes);
# they are environment, not host packages, so no BuildRequires here.

%description
%{summary}.

%package devel
Summary: Development files for %{name}
Obsoletes: qt5-qtjsbackend-devel < 5.2.0
Obsoletes: qt5-qtdeclarative-render2d-devel < 5.7.1-10
Provides:  %{name}-private-devel = %{version}-%{release}
Requires: %{name} = %{version}-%{release}
Requires: qt5-qtbase-devel
%description devel
%{summary}.

%package static
Summary: Static library files for %{name}
Requires: %{name}-devel = %{version}-%{release}
%description static
%{summary}.

%package examples
Summary: Programming examples for %{name}
Requires: %{name} = %{version}-%{release}
%description examples
%{summary}.


%prep
%setup -q -n %{qt_module}-everywhere-src-%{version}
%patch100 -p1 -b .irixfixes


%build
# Cross toolchain and Qt module overrides (must precede qmake).
export PATH=/tmp/sgug/gcc-fixed-install/bin:/tmp/sgug/binutils-sgot-install/bin:/usr/local/bin:/usr/bin:/bin:/tmp/sgug/fixed-tc/bin
export QMAKEMODULES=/tmp/sgug/qtstage2/usr/sgug/lib32/qt5/mkspecs/modules
export QMAKEFEATURES=/tmp/sgug/qtstage2/usr/sgug/lib32/qt5/mkspecs/features
rm -rf %{hostdata}/mkspecs
mkdir -p %{hostdata}/mkspecs/modules
cp -aT /tmp/sgug/qtstage2/usr/sgug/lib32/qt5/mkspecs/common %{hostdata}/mkspecs/common
cp -aT /tmp/sgug/qtstage2/usr/sgug/lib32/qt5/mkspecs/features %{hostdata}/mkspecs/features
cp -aT /tmp/sgug/qtstage2/usr/sgug/lib32/qt5/mkspecs/linux-g++ %{hostdata}/mkspecs/linux-g++
cp -aT /tmp/sgug/qtstage2/usr/sgug/lib32/qt5/mkspecs/linux-irix-g++ %{hostdata}/mkspecs/linux-irix-g++
cp -p /tmp/sgug/qtstage2/usr/sgug/lib32/qt5/mkspecs/qconfig.pri /tmp/sgug/qtstage2/usr/sgug/lib32/qt5/mkspecs/qmodule.pri /tmp/sgug/qtstage2/usr/sgug/lib32/qt5/mkspecs/qdevice.pri %{hostdata}/mkspecs/
export CC=/tmp/sgug/fixed-tc/bin/mips-sgi-irix6.5-gcc
export CXX=/tmp/sgug/fixed-tc/bin/mips-sgi-irix6.5-g++
QMAKE=/tmp/sgug/qt-rpmbuild/BUILD/qtbase-everywhere-src-5.13.2/bin/qmake
${QMAKE} \
  -qtconf /tmp/sgug/qtdecl-qt-irix.conf \
  PREFIX=%{_prefix} \
  %{qt_module}.pro
make -j10


%install
# Cross toolchain first on PATH (scriptlets do not inherit %%build env).
export PATH=/tmp/sgug/gcc-fixed-install/bin:/tmp/sgug/binutils-sgot-install/bin:/usr/local/bin:/usr/bin:/bin:/tmp/sgug/fixed-tc/bin
export QMAKEMODULES=/tmp/sgug/qtstage2/usr/sgug/lib32/qt5/mkspecs/modules
export QMAKEFEATURES=/tmp/sgug/qtstage2/usr/sgug/lib32/qt5/mkspecs/features
rm -rf %{buildroot}
make install INSTALL_ROOT=%{buildroot}

# qt.conf cannot express the QML install dir (no Qml key in Qt 5.13), the
# tools dir resolves to %%{_prefix}/bin, examples to %%{_prefix}/examples,
# and generated module .pri/.prf files follow QMAKE_MKSPECS into a
# host-side path; move everything to the native archdatadir layout so the
# payload matches the native RSE packages bit for bit in structure.
mkdir -p %{buildroot}%{sysroot}%{_qt5_archdatadir}
mv %{buildroot}%{sysroot}%{_prefix}/qml %{buildroot}%{sysroot}%{_qt5_archdatadir}/qml
mv %{buildroot}%{sysroot}%{_prefix}/examples %{buildroot}%{sysroot}%{_qt5_archdatadir}/examples
# Module tools land in %%{_prefix}/bin (QT_INSTALL_BINS fallback); move
# them to the native %%{_qt5_bindir} before linking.
mkdir -p %{buildroot}%{sysroot}%{_qt5_bindir}
mv %{buildroot}%{sysroot}%{_prefix}/bin/qml* %{buildroot}%{sysroot}%{_qt5_bindir}/
# Generated module metadata follows QMAKE_MKSPECS; relocate to target.
mkdir -p %{buildroot}%{sysroot}%{_qt5_archdatadir}/mkspecs/modules
mkdir -p %{buildroot}%{sysroot}%{_qt5_archdatadir}/mkspecs/features
mv %{buildroot}%{hostdata}/mkspecs/modules/qt_*.pri \
   %{buildroot}%{sysroot}%{_qt5_archdatadir}/mkspecs/modules/
mv %{buildroot}%{hostdata}/mkspecs/features/qml*.prf \
   %{buildroot}%{sysroot}%{_qt5_archdatadir}/mkspecs/features/ 2>/dev/null || true
# Host-only build metadata is not part of the target payload.
rm -rf %{buildroot}%{hostdata}
# QtQmlDevTools is built host_build (x86_64), so it is not part of the
# mips payload; target tools link the shared QtQml library instead.

# multilib: qv4global_p.h
mv %{buildroot}%{sysroot}%{_qt5_headerdir}/QtQml/%{version}/QtQml/private/qv4global_p.h \
   %{buildroot}%{sysroot}%{_qt5_headerdir}/QtQml/%{version}/QtQml/private/qv4global_p-32.h
install -p -m644 -D %{SOURCE5} %{buildroot}%{sysroot}%{_qt5_headerdir}/QtQml/%{version}/QtQml/private/qv4global_p.h

# hardlink files to %{_bindir}, add -qt5 postfix to not conflict
mkdir -p %{buildroot}%{sysroot}%{_bindir}
cd %{buildroot}%{sysroot}%{_qt5_bindir}
for i in * ; do
  case "${i}" in
    # qt4 conflicts
    qmlplugindump|qmlprofiler)
      ln -v  ${i} %{buildroot}%{sysroot}%{_bindir}/${i}-qt5
      ln -sv ${i} ${i}-qt5
      ;;
    # qtchooser stuff
    qml|qmlbundle|qmlmin|qmlscene)
      ln -v  ${i} %{buildroot}%{sysroot}%{_bindir}/${i}
      ln -v  ${i} %{buildroot}%{sysroot}%{_bindir}/${i}-qt5
      ln -sv ${i} ${i}-qt5
      ;;
    *)
      ln -v  ${i} %{buildroot}%{sysroot}%{_bindir}/${i}
      ;;
  esac
done

## .prl/.la file love
# nuke .prl reference(s) to %%buildroot, excessive (.la-like) libs
cd %{buildroot}%{sysroot}%{_qt5_libdir}
for prl_file in libQt5*.prl ; do
  sed -i -e "/^QMAKE_PRL_BUILD_DIR/d" ${prl_file}
  rm -fv "$(basename ${prl_file} .prl).la"
  sed -i -e "/^QMAKE_PRL_LIBS/d" ${prl_file}
done

# strip target binaries with the cross strip (host strip cannot do N32).
# Covers shared libs, tools and static archives (debug info only).
mips-sgi-irix6.5-strip %{buildroot}%{sysroot}%{_qt5_libdir}/libQt5*.so.5.13.2
mips-sgi-irix6.5-strip -g %{buildroot}%{sysroot}%{_qt5_libdir}/libQt5*.a
for t in %{buildroot}%{sysroot}%{_qt5_bindir}/qml* ; do
  test -L "$t" || mips-sgi-irix6.5-strip "$t"
done

# flatten: RPM payload paths start at %%{_prefix}, not the sysroot nest
mkdir -p %{buildroot}%{_prefix}
mv %{buildroot}%{sysroot}%{_prefix}/* %{buildroot}%{_prefix}/
rm -rf %{buildroot}/home


%files
%license LICENSE.LGPL*
%{_qt5_libdir}/libQt5Qml.so.5*
%{_qt5_libdir}/libQt5Quick.so.5*
%{_qt5_libdir}/libQt5QuickWidgets.so.5*
# IRIX has no desktop GL (RSE qtbase is -no-opengl), so the quick-particles
# feature is always off and libQt5QuickParticles is never built (Qt 5.13.2).
#%%{_qt5_libdir}/libQt5QuickParticles.so.5*
%{_qt5_libdir}/libQt5QuickShapes.so.5*
%{_qt5_libdir}/libQt5QuickTest.so.5*
%{_qt5_plugindir}/qmltooling/
%{_qt5_archdatadir}/qml/

%files devel
%{_bindir}/qml*
%{_qt5_bindir}/qml*
%{_qt5_headerdir}/Qt*/
%{_qt5_libdir}/libQt5Qml.so
%{_qt5_libdir}/libQt5Qml.prl
%{_qt5_libdir}/libQt5Quick*.so
%{_qt5_libdir}/libQt5Quick*.prl
%dir %{_qt5_libdir}/cmake/Qt5Quick*/
%{_qt5_libdir}/cmake/Qt5*/Qt5*Config*.cmake
%{_qt5_libdir}/pkgconfig/Qt5*.pc
%{_qt5_archdatadir}/mkspecs/modules/*.pri
%{_qt5_archdatadir}/mkspecs/features/*.prf
%dir %{_qt5_libdir}/cmake/Qt5Qml/
%{_qt5_libdir}/cmake/Qt5Qml/Qt5Qml_*Factory.cmake

%files static
%{_qt5_libdir}/libQt5PacketProtocol.a
%{_qt5_libdir}/libQt5PacketProtocol.prl
%{_qt5_libdir}/libQt5QmlDebug.a
%{_qt5_libdir}/libQt5QmlDebug.prl

%files examples
%{_qt5_examplesdir}/


%changelog
* Thu Nov 26 2026 sgug <sgug@irix> - 5.13.2-1
- IRIX cross-build (Linux host -> IRIX 6.5 N32), same sources and
  IRIX fixes as the native port
