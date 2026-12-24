# CMake toolchain file: Linux host -> IRIX 6.5 N32 target (mips-sgi-irix6.5).
# Usage: cmake -DCMAKE_TOOLCHAIN_FILE=/home/ivan/cross/webkit/irix-toolchain.cmake ...
set(CMAKE_SYSTEM_NAME Linux)
set(CMAKE_SYSTEM_PROCESSOR mips)

set(IRIX_SYSROOT /home/ivan/irix-sysroot)
set(QT_STAGE /home/ivan/irix-sysroot)
set(FIXED_TC /home/ivan/irix-cross)
set(CMAKE_SYSROOT ${IRIX_SYSROOT})
set(CMAKE_FIND_ROOT_PATH ${QT_STAGE} ${IRIX_SYSROOT})

# Never find host programs via the sysroot; they come from PATH.
set(CMAKE_FIND_ROOT_PATH_MODE_PROGRAM NEVER)
# Libraries, headers and packages come from the sysroot only.
set(CMAKE_FIND_ROOT_PATH_MODE_LIBRARY ONLY)
set(CMAKE_FIND_ROOT_PATH_MODE_INCLUDE ONLY)
set(CMAKE_FIND_ROOT_PATH_MODE_PACKAGE ONLY)

set(CROSS_PREFIX /home/ivan/irix-cross/bin/mips-sgi-irix6.5)
set(CMAKE_C_COMPILER ${CROSS_PREFIX}-gcc)
set(CMAKE_CXX_COMPILER ${CROSS_PREFIX}-g++)
# NOTE: the proof gcc prefix holds no binutils; those live in irix-cross.
# (No -femultls: this GCC was built without emulated TLS; ThreadSpecific
# pthread keys cover the few thread_local uses instead.)
# NOTE: the proof gcc prefix holds no binutils; those live in irix-cross.
set(CROSS_BINUTILS /home/ivan/irix-cross/bin)
set(CMAKE_AR ${CROSS_BINUTILS}/mips-sgi-irix6.5-ar)
set(CMAKE_RANLIB ${CROSS_BINUTILS}/mips-sgi-irix6.5-ranlib)
# Never let cmake execute target binaries as build tools.
set(CMAKE_MAKE_PROGRAM /usr/bin/gmake)

# pkg-config must resolve target .pc files only.
set(ENV{PKG_CONFIG_SYSROOT_DIR} ${IRIX_SYSROOT})
set(ENV{PKG_CONFIG_LIBDIR} "${IRIX_SYSROOT}/usr/sgug/lib32/pkgconfig:${IRIX_SYSROOT}/usr/sgug/share/pkgconfig:${IRIX_SYSROOT}/usr/lib32/pkgconfig")

# Build-script interpreters (host tools, run at build time).
set(PYTHON_EXECUTABLE /home/ivan/cross/hosttools/root/usr/bin/python2)
set(RUBY_EXECUTABLE /home/ivan/cross/hosttools/root/usr/bin/ruby-mri)
set(PERL_EXECUTABLE /usr/bin/perl)

# Host Qt 5.13.2 code generators (see irix-pretargets.cmake).
set(HOST_QT_BIN /home/ivan/cross/hosttools/root/usr/lib64/qt5/bin)

# Target Qt for find_package(Qt5 ...). Per-module configs derive from here.
set(Qt5_DIR ${QT_STAGE}/usr/sgug/lib32/cmake/Qt5)

# Extra target link dirs (transitive NEEDED resolution via -rpath-link).
set(IRIX_RPATH_LINK "-Wl,-rpath-link,${QT_STAGE}/usr/sgug/lib32 -Wl,-rpath-link,${IRIX_SYSROOT}/usr/sgug/lib32 -Wl,-rpath-link,${IRIX_SYSROOT}/usr/lib32 -Wl,-rpath-link,${IRIX_SYSROOT}/lib32")
set(CMAKE_EXE_LINKER_FLAGS_INIT ${IRIX_RPATH_LINK})
set(CMAKE_SHARED_LINKER_FLAGS_INIT ${IRIX_RPATH_LINK})
# cmake omits its detected implicit link libraries from shared and executable
# link lines in this cross setup (cmake 3.31.10 writes only explicit
# target_link_libraries into link.txt). Spell the standard libraries out so
# every link gets them; order mirrors the detected implicit set.
# (STANDARD_LIBRARIES form proven unusable: cmake joins the list with
# semicolons into a single ld argument.)
add_link_options(-B${FIXED_TC}/bin -L${QT_STAGE}/usr/sgug/lib32 -lstdc++ -lm -lgcc_s -lgcc -lc)
# NOTE: do NOT add -Wl,-Bsymbolic-functions here. It makes this GNU ld die
# with EINVAL (final link failed: Bad value) on -O2 objects (proven with
# and without it on identical inputs). Upstream builds without it.
# Post-platform hook (see irix-override.cmake): clears the Linux
# WebCore and WebKit exceed the MIPS N32 small-model GOT (R_MIPS_CALL16
# relocation overflows when linking libQt5WebKit); extended GOT for all
# cross-compiled code. Harmless for small objects.
add_compile_options(-mxgot -B${FIXED_TC}/bin)
# platform -rdynamic that the MIPS GCC rejects.
set(CMAKE_USER_MAKE_RULES_OVERRIDE /home/ivan/cross/webkit/irix-override.cmake)
