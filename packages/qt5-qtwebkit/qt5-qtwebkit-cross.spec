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

## qt5-qtwebkit IRIX cross-build spec (Linux host -> IRIX 6.5 N32).
## Host cmake 3.31 with irix-toolchain.cmake, target Qt 5.13.2 staged in
## the sysroot. Produces the same binary layout as the native RSE spec.
##
## WebKit2 is OFF: the target QtGui has no OpenGL support
## (Qt5Gui_OPENGL_IMPLEMENTATION is empty) and QtQuick cannot run on the
## target, so the GL-composited QQuickWebView stack cannot build. This
## package ships WebKit1 (QtWebKit + QtWebKitWidgets/QWebView, raster
## QWidget rendering, no GL needed). All WebKit2 hunks stay in Patch100;
## they apply cleanly and stand ready if GL ever arrives.
%global qt_module qtwebkit

%global prerel alpha3
%global prerel_tag -%{prerel}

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

## NOTE: Lots of files in various subdirectories have the same name (such as
## "LICENSE") so this short macro allows us to distinguish them by using their
## directory names (from the source tree) as prefixes for the files.
%global add_to_license_files() \
        mkdir -p _license_files ; \
        cp -p %1 _license_files/$(echo '%1' | sed -e 's!/!.!g')

Name:           qt5-%{qt_module}
Version:        5.212.0
Release:        0.47.%{?prerel}%{?dist}
Summary:        Qt5 - QtWebKit components
License:        LGPLv2 and BSD
URL:            https://github.com/qtwebkit/qtwebkit
Source0:        %{qt_module}-%{version}%{?prerel_tag}.tar.xz
# Fedora URL (reference only, network fetch disabled for cross builds):
# https://github.com/qtwebkit/qtwebkit/releases/download/ (upstream tarball)

# Patch for new CMake policy CMP0071 to explicitly use old behaviour.
Patch2:         qtwebkit-5.212.0_cmake_cmp0071.patch
Patch3:         qtwebkit-missing-semicolons.patch

# IRIX 6.5 port (QtWebKit 5.212, Qt 5.13.2 RSE), 21 files: C99-math
# builtins (MathExtras/StdLibExtras), tm_*/timegm (Platform), memalign
# (FastMalloc), RAM guess (RAMSize), getrlimit stack bounds (StackBounds),
# zeroFd/mmap (OSAllocator), pthread-TSD stack (MachineStackMarker), QLibrary
# guard (FileSystem.h), MAP_FILE guard (FileSystem.cpp), inttypes include
# (ParsedContentRange), QLibrary/typedef guards (Module.h/ModuleQt.cpp,
# InjectedBundle.h/InjectedBundleQt.cpp, QtPlatformPlugin.h/.cpp),
# bearer/im guards (NetworkStateNotifier, qquickwebview).
Patch100:       qtwebkit-5.212.0-irixfixes.patch
# 32-bit big-endian CLoop (LLInt) payload-offset fix. Applied in %prep; the
# JIT-off interpreter needs it to read JSValue payloads correctly on big-endian.
Patch101:       qtwebkit-cloop-bigendian.patch

# Cross note: the build needs the mips-sgi-irix6.5 cross gcc/binutils and
# the sysroot target Qt staged beforehand; they are environment, not host
# packages, so no live BuildRequires are listed. The Fedora requirements
# below are kept as comments documenting the sysroot contents.
# Fedora BuildRequires (for reference; satisfied from the sysroot/RSE):
#BuildRequires:  bison
#BuildRequires:  cmake
#BuildRequires:  flex
#BuildRequires:  pkgconfig(fontconfig)
#BuildRequires:  pkgconfig(libwoff2dec)
#BuildRequires:  pkgconfig(gio-2.0)
#BuildRequires:  pkgconfig(glib-2.0)
#BuildRequires:  gperf
#BuildRequires:  pkgconfig(gstreamer-1.0)
#BuildRequires:  pkgconfig(gstreamer-app-1.0)
#BuildRequires:  hyphen-devel
#BuildRequires:  pkgconfig(icu-i18n) pkgconfig(icu-uc)
#BuildRequires:  libjpeg-devel
#BuildRequires:  pkgconfig(libpng)
#BuildRequires:  pkgconfig(libwebp)
#BuildRequires:  pkgconfig(xcomposite)
#BuildRequires:  pkgconfig(xrender)
#BuildRequires:  pkgconfig(libxslt)
#BuildRequires:  pkgconfig(gl)
#BuildRequires:  pkgconfig(gstreamer-gl-1.0)
#BuildRequires:  pkgconfig(gstreamer-mpegts-1.0)
#BuildRequires:  perl-generators
#BuildRequires:  python2
#BuildRequires:  qt5-qtbase-devel
#BuildRequires:  pkgconfig(ruby)
#BuildRequires:  rubygems
#BuildRequires:  pkgconfig(sqlite3)
#BuildRequires:  pkgconfig(zlib)
#BuildRequires:  findutils
#BuildRequires:  pngcrush
#BuildRequires:  qt5-qtbase-private-devel
# (qtdeclarative/location/sensors/webchannel/docs subpackages omitted for
# IRIX: no bearer/location/sensors stack, no Quick/GL, no qdoc in the
# cross environment.)

# Install root. This MUST be identical to what the %files check uses, so
# define it as %%{buildroot} itself rather than reconstructing the path:
# the host rpm leaves %%{_arch} unexpanded for foreign targets, so any
# hand-built root (even a correct-looking .mips one) diverges from the
# check root and every file is "not found". Verified: install and check
# agree if and only if both use %%{buildroot}.
%global crossroot %{buildroot}
%global webkitdir /home/ivan/cross/qtwebkit-work

# We're supposed to specify versions here, but these crap Google libs don't do
# normal releases. Accordingly, they're not suitable to be system libs.
Provides:       bundled(angle)
Provides:       bundled(brotli)
Provides:       bundled(woff2)


%description
%{summary}

%package        devel
Summary:        Development files for %{name}
Requires:       %{name} = %{version}-%{release}
Requires:       qt5-qtbase-devel

%description    devel
The %{name}-devel package contains libraries and header files for
developing applications that use %{name}.


%prep
%setup -q -n %{qt_module}-%{version}%{?prerel_tag}
%patch2 -p1 -b .cmake_cmp0071
%patch3 -p1 -b .missing_semicolons
%patch100 -p1 -b .irixfixes
%patch101 -p1 -b .cloop

# Fedora ran pngcrush over embedded pngs (libpng iCCP warnings,
# https://bugzilla.redhat.com/1639422); skipped for cross (host
# findutils/pngcrush not part of the cross environment).
# find -name \*.png | xargs -n1 pngcrush -ow -fix

# ppc64le failed once with
# make[2]: *** No rule to make target 'Source/WebCore/Resources/textAreaResizeCorner.png', needed by 'Source/WebKit/qrc_WebCore.cpp'.  Stop.
test -f Source/WebCore/Resources/textAreaResizeCorner.png


%build
# Cross toolchain (must precede cmake). Proof compiler first on PATH so
# the production libstdc++ (missing C99 math) is never picked up; host
# cmake 3.31 so the host /usr/bin/cmake is never used.
export PATH=$HOME/.local/bin:/home/ivan/irix-cross/bin:/home/ivan/cross/hosttools/root/usr/bin:/usr/local/bin:/usr/bin:/bin
# NOTE: hosttools bindir must be on PATH (after pip cmake, before /usr/bin):
# the WebKit perl generators invoke bare `gperf`, and only hosttools has it.
# $HOME/.local/bin stays first so pip cmake 3.31 wins over the broken
# hosttools cmake.
# Target prefix for find_package(Qt5 ...); the toolchain file also pins
# Qt5_DIR at the sysroot cmake configs.
export CMAKE_PREFIX_PATH=/home/ivan/irix-sysroot/usr/sgug
# pkg-config must resolve target .pc files only (mirrors the toolchain
# ENV settings so the result matches a plain-ve toolchain build).
export PKG_CONFIG_SYSROOT_DIR=/home/ivan/irix-sysroot
export PKG_CONFIG_LIBDIR="/home/ivan/irix-sysroot/usr/sgug/lib32/pkgconfig:/home/ivan/irix-sysroot/usr/sgug/share/pkgconfig:/home/ivan/irix-sysroot/usr/lib32/pkgconfig"
# Host runtime libs (hosttools ruby-mri etc. link against these; the
# toolchain points at hosttools interpreters by absolute path, so they
# must be loadable at build time). RUBYLIB supplies the relocated
# ruby stdlib/rubygems/arch dirs (the binary's built-in paths point at
# /usr, which is wrong for the extracted hosttools tree).
export LD_LIBRARY_PATH=/home/ivan/cross/hosttools/root/usr/lib64
export RUBYLIB=/home/ivan/cross/hosttools/root/usr/share/rubygems:/home/ivan/cross/hosttools/root/usr/share/ruby:/home/ivan/cross/hosttools/root/usr/lib64/ruby
export CC=/home/ivan/irix-cross/bin/mips-sgi-irix6.5-gcc
export CXX=/home/ivan/irix-cross/bin/mips-sgi-irix6.5-g++
# Out-of-source build (mirrors the proven manual build; never configure
# in the source tree).
mkdir -p build.irix
cd build.irix
# RSE Qt was built without visibility support, so Q_DECL_EXPORT (and hence
# QWEBKIT_EXPORT) is empty; combined with -fvisibility=hidden this hides
# the entire public API, which the linker then drops from the DSOs.
# The cross compiler honors visibility attributes, so declare support here.
# ---------------------------------------------------------------------------
# JIT is intentionally DISABLED for this release.
#
# The experimental IRIX/MIPS JavaScriptCore JIT carried in the development
# tree is INCOMPLETE and UNSAFE: it aborts during JavaScript execution
# (N32 call-frame and JSValue ABI handling are unfinished). Do NOT enable
# -DENABLE_JIT=ON for a release build. This package ships the stable
# C-loop / LLInt interpreter only.
#
# The 32-bit big-endian CLoop payload-offset fix (Patch101) IS applied so the
# JIT-off interpreter reads JSValue payloads correctly on big-endian.
# ---------------------------------------------------------------------------
~/.local/bin/cmake \
        -DCMAKE_TOOLCHAIN_FILE=%{webkitdir}/irix-toolchain.cmake \
        -DCMAKE_MAKE_PROGRAM=/usr/bin/gmake \
        -DCMAKE_PREFIX_PATH=/home/ivan/irix-sysroot/usr/sgug \
        -DQMAKE_EXECUTABLE=/home/ivan/cross/hosttools/root/usr/lib64/qt5/bin/qmake \
        -DGPERF_EXECUTABLE=/home/ivan/cross/hosttools/root/usr/bin/gperf \
        -DRUBY_EXECUTABLE=/home/ivan/cross/hosttools/root/usr/bin/ruby-mri \
        -DPKG_CONFIG_EXECUTABLE=/usr/bin/pkg-config \
        -DCMAKE_PROJECT_INCLUDE=%{webkitdir}/irix-pretargets.cmake \
        -DPORT=Qt \
        -DCMAKE_BUILD_TYPE=Release \
        -DCMAKE_INSTALL_PREFIX=/usr/sgug \
        -DCMAKE_INSTALL_LIBDIR=lib32 \
        -DZLIB_INCLUDE_DIR=/home/ivan/irix-sysroot/usr/sgug/include \
        -DZLIB_LIBRARY=/home/ivan/irix-sysroot/usr/sgug/lib32/libz.so \
        -DENABLE_WEBKIT2=OFF \
        -DENABLE_TOOLS=OFF \
        -DENABLE_JIT=OFF \
        -DUSE_SYSTEM_MALLOC=ON \
        -DENABLE_QT_WEBCHANNEL=OFF \
        -DENABLE_GEOLOCATION=OFF \
        -DENABLE_DEVICE_ORIENTATION=OFF \
        -DENABLE_API_TESTS=OFF \
        -DENABLE_NETSCAPE_PLUGIN_API=OFF \
        -DENABLE_GAMEPAD_DEPRECATED=OFF \
        -DUSE_GSTREAMER=OFF \
        -DENABLE_VIDEO=OFF \
        -DENABLE_OPENGL=OFF \
        -DCMAKE_SKIP_RPATH=ON \
        -DCMAKE_C_FLAGS_RELEASE:STRING="-O2 -DNDEBUG" \
        -DCMAKE_CXX_FLAGS_RELEASE:STRING="-O2 -DNDEBUG" \
        -DCMAKE_VERBOSE_MAKEFILE:BOOL=ON \
        -DCMAKE_CXX_FLAGS:STRING="-DQT_VISIBILITY_AVAILABLE" \
        ..
# GNU ld 2.23 cannot consume versioned WEAK symbols (BFD assert elflink.c:2543). The WebKitWidgets version script is Qt_5 { *; } plus Qt_5.x tags so it hides nothing; dropping it loses nothing and matches the unversioned RSE Qt libs. Strip it for WebKitWidgets link only; main libQt5WebKit stays versioned.
find . -path "*WebKitWidgets*" -name link.txt -exec sed -i "s|-Wl,--version-script,[^ ]*||" {} +
# -O2 is mandatory, not a tuning choice: at -O0 this gcc emits
# t3-relative GOT_PAGE references in thunks that GNU ld cannot resolve
# in a library this size. Parallelism is RAM-bound (unity TUs peak near
# 2 GB per cc1plus at -O2); size -j to the build host accordingly.
make -j12


%install
# Cross toolchain first on PATH (scriptlets do not inherit %%build env).
export PATH=/home/ivan/irix-cross/bin:/home/ivan/cross/hosttools/root/usr/bin:/usr/local/bin:/usr/bin:/bin
rm -rf %{crossroot}
cd build.irix
make install DESTDIR=%{crossroot}
cd ..

find %{crossroot} -name '*.la' -exec rm -f {} ';'

# strip target binaries with the cross strip (host strip cannot do N32).
mips-sgi-irix6.5-strip %{crossroot}%{_qt5_libdir}/libQt5WebKit.so.5.212.0
mips-sgi-irix6.5-strip %{crossroot}%{_qt5_libdir}/libQt5WebKitWidgets.so.5.212.0

# Headers install directly under %%{_includedir}; move them under the
# qt5 infix to match the RSE layout (same class of relocation as the
# declarative cross spec).
mkdir -p %{crossroot}%{_qt5_headerdir}
mv %{crossroot}%{_includedir}/QtWebKit %{crossroot}%{_includedir}/QtWebKitWidgets %{crossroot}%{_qt5_headerdir}/
# Generated module metadata lands directly under the install prefix;
# relocate to the target archdatadir to match the RSE layout.
mkdir -p %{crossroot}%{_qt5_archdatadir}/mkspecs/modules
mv %{crossroot}%{_prefix}/mkspecs/modules/*.pri %{crossroot}%{_qt5_archdatadir}/mkspecs/modules/
rm -rf %{crossroot}%{_prefix}/mkspecs
# The generated .pri files hardcode the pre-relocation include path
# (cmake emits absolute paths for a custom prefix); rewrite to the
# module-variable form used by sibling RSE Qt modules.
sed -i 's#/usr/sgug/include#$$QT_MODULE_INCLUDE_BASE#g' %{crossroot}%{_qt5_archdatadir}/mkspecs/modules/qt_lib_webkit*.pri

# Finally, copy over and rename various files for %%license inclusion
%add_to_license_files Source/JavaScriptCore/COPYING.LIB
%add_to_license_files Source/JavaScriptCore/icu/LICENSE
%add_to_license_files Source/ThirdParty/ANGLE/LICENSE
%add_to_license_files Source/ThirdParty/ANGLE/src/third_party/compiler/LICENSE
%add_to_license_files Source/ThirdParty/ANGLE/src/third_party/murmurhash/LICENSE
%add_to_license_files Source/WebCore/icu/LICENSE
%add_to_license_files Source/WebCore/LICENSE-APPLE
%add_to_license_files Source/WebCore/LICENSE-LGPL-2
%add_to_license_files Source/WebCore/LICENSE-LGPL-2.1
%add_to_license_files Source/WebInspectorUI/UserInterface/External/CodeMirror/LICENSE
%add_to_license_files Source/WebInspectorUI/UserInterface/External/Esprima/LICENSE
%add_to_license_files Source/WTF/icu/LICENSE
%add_to_license_files Source/WTF/wtf/dtoa/COPYING
%add_to_license_files Source/WTF/wtf/dtoa/LICENSE


%files
%license LICENSE.LGPLv21 _license_files/*
%{_qt5_libdir}/libQt5WebKit.so.5
%{_qt5_libdir}/libQt5WebKit.so.5.212.0
%{_qt5_libdir}/libQt5WebKitWidgets.so.5
%{_qt5_libdir}/libQt5WebKitWidgets.so.5.212.0

%files devel
%{_qt5_headerdir}/QtWebKit/
%{_qt5_headerdir}/QtWebKitWidgets/
%{_qt5_libdir}/libQt5WebKit.so
%{_qt5_libdir}/libQt5WebKitWidgets.so
%{_qt5_libdir}/cmake/Qt5WebKit/Qt5WebKitConfig.cmake
%{_qt5_libdir}/cmake/Qt5WebKit/Qt5WebKitConfigVersion.cmake
%{_qt5_libdir}/cmake/Qt5WebKit/WebKitTargets.cmake
%{_qt5_libdir}/cmake/Qt5WebKit/WebKitTargets-release.cmake
%{_qt5_libdir}/cmake/Qt5WebKitWidgets/Qt5WebKitWidgetsConfig.cmake
%{_qt5_libdir}/cmake/Qt5WebKitWidgets/Qt5WebKitWidgetsConfigVersion.cmake
%{_qt5_libdir}/cmake/Qt5WebKitWidgets/Qt5WebKitWidgetsTargets.cmake
%{_qt5_libdir}/cmake/Qt5WebKitWidgets/Qt5WebKitWidgetsTargets-release.cmake
%{_qt5_libdir}/pkgconfig/Qt5WebKit.pc
%{_qt5_libdir}/pkgconfig/Qt5WebKitWidgets.pc
%{_qt5_archdatadir}/mkspecs/modules/qt_lib_webkit.pri
%{_qt5_archdatadir}/mkspecs/modules/qt_lib_webkit_private.pri
%{_qt5_archdatadir}/mkspecs/modules/qt_lib_webkitwidgets.pri
%{_qt5_archdatadir}/mkspecs/modules/qt_lib_webkitwidgets_private.pri


%changelog
* Wed Dec 09 2026 sgug <sgug@irix> - 5.212.0-0.47.alpha3.sgug
- Apply the 32-bit big-endian CLoop (LLInt) payload-offset fix (Patch101):
  read JSValue payloads for Structure::m_prototype and Callee on big-endian,
  fixing the runtime SIGBUS in CLoop::execute with the JIT-off interpreter.
* Thu Nov 26 2026 sgug <sgug@irix> - 5.212.0-0.41.alpha3.sgug
- IRIX cross-build (Linux host -> IRIX 6.5 N32), same sources and IRIX
  fixes as the native port; cmake cross-build with IRIX toolchain,
  WebKit1 only (no OpenGL/QtQuick on the target, so no WebKit2).
