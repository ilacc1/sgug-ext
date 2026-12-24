# Included after platform files via CMAKE_USER_MAKE_RULES_OVERRIDE.
# The Linux platform defaults put -rdynamic in the shared-library link
# flags (used for executable links too); the MIPS GCC rejects it.
set(CMAKE_SHARED_LIBRARY_LINK_C_FLAGS "")
set(CMAKE_SHARED_LIBRARY_LINK_CXX_FLAGS "")
