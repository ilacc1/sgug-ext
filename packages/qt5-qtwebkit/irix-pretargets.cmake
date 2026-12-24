# Included via -DCMAKE_PROJECT_INCLUDE: pre-create the Qt code-generator
# targets so the target Qt5 configs skip theirs (if (NOT TARGET ...)).
# Without this, AUTOMOC/rcc/uic would use MIPS binaries that cannot run
# on the Linux host.
add_executable(Qt5::moc IMPORTED)
set_target_properties(Qt5::moc PROPERTIES
    IMPORTED_LOCATION /home/ivan/cross/hosttools/root/usr/lib64/qt5/bin/moc)
add_executable(Qt5::rcc IMPORTED)
set_target_properties(Qt5::rcc PROPERTIES
    IMPORTED_LOCATION /home/ivan/cross/hosttools/root/usr/lib64/qt5/bin/rcc)
add_executable(Qt5::uic IMPORTED)
set_target_properties(Qt5::uic PROPERTIES
    IMPORTED_LOCATION /home/ivan/cross/hosttools/root/usr/lib64/qt5/bin/uic)
